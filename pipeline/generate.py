#!/usr/bin/env python3
"""Rewrite each downloaded problem and write its answer + 3 solutions with Claude.

    python pipeline/generate.py --batch 50          # next 50 problems (core set first)
    python pipeline/generate.py --topic two-pointers --batch 10
    python pipeline/generate.py --only two-sum      # (re)generate one problem
    python pipeline/generate.py --resume            # retry problems in failed.json too

Reads raw/problems/<slug>.json (from fetch.py) and writes
content/problems/<slug>/ : meta.json, question.md, answer.md, brute.py,
better.py, optimal.py, notes.json.

Every result is checked before it is saved:
  * each .py file runs against its own cases in a subprocess (5 s timeout)
    and must return the expected outputs, within the 2,000-step animation budget;
  * question.md must be original: difflib ratio <= 0.5 against the raw statement,
    no shared run of 12+ words, little 8-word shingle overlap.
Failures are retried up to 2 times with the errors fed back to the model, then
logged to pipeline/failed.json and skipped.
"""

from __future__ import annotations

import argparse
import json
import os
import shutil
import sys
import tempfile
import time
from pathlib import Path

from common import (
    CONTENT,
    PIPELINE,
    RAW_PROBLEMS,
    STATION_SLUGS,
    is_complete,
    load_core_set,
    load_json,
    originality_report,
    stations_for_tags,
    validate_folder,
    write_json,
)

try:
    from dotenv import load_dotenv

    load_dotenv(PIPELINE.parent / ".env")
except ImportError:  # optional
    pass

DEFAULT_MODEL = os.environ.get("CODEFLOW_MODEL", "claude-sonnet-5-5")
# USD per million tokens (input, output). Update if pricing changes.
PRICES = {
    "claude-sonnet-5-5": (2.0, 10.0),
    "claude-opus-5-5": (4.0, 20.0),
    "claude-haiku-5-5": (0.10, 0.50),
}
MAX_ATTEMPTS = 3  # first try + 2 retries
FAILED = PIPELINE / "failed.json"

NOTE_LIST = {
    "type": "array",
    "items": {
        "type": "object",
        "properties": {"line": {"type": "integer"}, "text": {"type": "string"}},
        "required": ["line", "text"],
        "additionalProperties": False,
    },
}
SCHEMA = {
    "type": "object",
    "properties": {
        "pattern": {"type": "string"},
        "topics": {"type": "array", "items": {"type": "string", "enum": STATION_SLUGS}},
        "whyFaster": {
            "type": "object",
            "properties": {"better": {"type": "string"}, "optimal": {"type": "string"}},
            "required": ["better", "optimal"],
            "additionalProperties": False,
        },
        "question_md": {"type": "string"},
        "answer_md": {"type": "string"},
        "brute_py": {"type": "string"},
        "better_py": {"type": "string"},
        "optimal_py": {"type": "string"},
        "notes": {
            "type": "object",
            "properties": {"brute": NOTE_LIST, "better": NOTE_LIST, "optimal": NOTE_LIST},
            "required": ["brute", "better", "optimal"],
            "additionalProperties": False,
        },
    },
    "required": ["pattern", "topics", "whyFaster", "question_md", "answer_md", "brute_py", "better_py", "optimal_py", "notes"],
    "additionalProperties": False,
}


class Usage:
    def __init__(self, model: str):
        self.model = model
        self.input = 0
        self.output = 0
        self.calls = 0

    def add(self, usage) -> None:
        self.calls += 1
        self.input += (usage.input_tokens or 0) + (getattr(usage, "cache_read_input_tokens", 0) or 0) + (
            getattr(usage, "cache_creation_input_tokens", 0) or 0
        )
        self.output += usage.output_tokens or 0

    def cost(self) -> float:
        pin, pout = PRICES.get(self.model, (0.0, 0.0))
        return self.input / 1e6 * pin + self.output / 1e6 * pout

    def summary(self) -> str:
        return (
            f"{self.calls} API calls · {self.input:,} input tokens · {self.output:,} output tokens · "
            f"≈ ${self.cost():.2f} ({self.model})"
        )


def read_prompt(name: str) -> str:
    return (PIPELINE / "prompts" / name).read_text(encoding="utf-8")


def example_files() -> tuple[str, str]:
    ex = CONTENT / "two-sum"
    if (ex / "question.md").exists():
        return (ex / "question.md").read_text(encoding="utf-8"), (ex / "optimal.py").read_text(encoding="utf-8")
    return "(none)", "(none)"


def build_messages(raw: dict, feedback: str) -> tuple[str, str]:
    system = read_prompt("system.md").replace("{stations}", ", ".join(STATION_SLUGS))
    ex_q, ex_opt = example_files()
    tags = [t["slug"] for t in raw.get("topicTags") or []]
    user = read_prompt("problem.md")
    for key, value in {
        "{id}": str(raw["questionFrontendId"]),
        "{title}": raw["title"],
        "{difficulty}": raw["difficulty"],
        "{tags}": ", ".join(tags) or "none",
        "{hints}": " | ".join(raw.get("hints") or []) or "none",
        "{content}": raw["content"],
        "{example_question}": ex_q,
        "{example_optimal}": ex_opt,
        "{feedback}": feedback,
    }.items():
        user = user.replace(key, value)
    return system, user


def call_claude(client, model: str, system: str, user: str, usage: Usage, fallback: bool) -> dict:
    params = dict(
        model=model,
        max_tokens=32000,
        system=system,
        messages=[{"role": "user", "content": user}],
        output_config={"format": {"type": "json_schema", "schema": SCHEMA}},
    )
    if fallback:
        # Server-side refusal fallback: if the model declines, the API re-runs
        # the request on a suitable fallback model inside the same call.
        with client.beta.messages.stream(betas=["server-side-fallback-2026-07-01"], fallbacks="default", **params) as stream:
            message = stream.get_final_message()
    else:
        with client.messages.stream(**params) as stream:
            message = stream.get_final_message()
    usage.add(message.usage)
    if message.stop_reason == "refusal":
        raise RuntimeError("model declined the request")
    if message.stop_reason == "max_tokens":
        raise RuntimeError("response was cut off (max_tokens)")
    text = next(b.text for b in message.content if b.type == "text")
    return json.loads(text)


def write_folder(folder: Path, raw: dict, data: dict, index_row: dict | None) -> None:
    folder.mkdir(parents=True, exist_ok=True)
    slug = raw["titleSlug"]
    topics = [t for t in data["topics"] if t in STATION_SLUGS] or stations_for_tags([t["slug"] for t in raw.get("topicTags") or []])
    meta = {
        "id": int(raw["questionFrontendId"]),
        "title": raw["title"],
        "slug": slug,
        "difficulty": raw["difficulty"],
        "topics": topics[:3],
        "pattern": data["pattern"].strip(),
        "leetcodeUrl": (index_row or {}).get("url") or f"https://leetcode.com/problems/{slug}/",
        "hasAnimation": True,
        "whyFaster": data["whyFaster"],
    }
    write_json(folder / "meta.json", meta)
    (folder / "question.md").write_text(data["question_md"].strip() + "\n", encoding="utf-8")
    (folder / "answer.md").write_text(data["answer_md"].strip() + "\n", encoding="utf-8")
    for level in ("brute", "better", "optimal"):
        (folder / f"{level}.py").write_text(data[f"{level}_py"].rstrip() + "\n", encoding="utf-8")
    notes = {level: {str(n["line"]): n["text"] for n in data["notes"][level]} for level in ("brute", "better", "optimal")}
    write_json(folder / "notes.json", notes)


def generate_one(client, model: str, slug: str, usage: Usage, fallback: bool) -> tuple[bool, list[str]]:
    raw = load_json(RAW_PROBLEMS / f"{slug}.json")
    if raw is None:
        return False, ["raw/problems/<slug>.json not found - run fetch.py first"]
    index_row = next((p for p in load_json(RAW_PROBLEMS.parent / "index.json", []) if p["slug"] == slug), None)
    feedback = ""
    errors: list[str] = []
    for attempt in range(1, MAX_ATTEMPTS + 1):
        print(f"  attempt {attempt}/{MAX_ATTEMPTS}")
        system, user = build_messages(raw, feedback)
        try:
            data = call_claude(client, model, system, user, usage, fallback)
        except Exception as exc:  # noqa: BLE001 - log and retry
            errors = [f"API/parse error: {exc}"]
            print(f"    {errors[0]}")
            continue
        orig = originality_report(data["question_md"], raw["content"])
        errors = []
        if not orig["ok"]:
            errors.append(
                f"question.md is too close to the original (ratio {orig['ratio']}, longest shared run "
                f"{orig['longestRun']} words, 8-word overlap {orig['shingle8']}). Rewrite it with new framing and wording."
            )
        with tempfile.TemporaryDirectory() as tmp:
            tmp_folder = Path(tmp) / slug
            write_folder(tmp_folder, raw, data, index_row)
            errors += validate_folder(tmp_folder)
            if not errors:
                dest = CONTENT / slug
                if dest.exists():
                    shutil.rmtree(dest)
                shutil.copytree(tmp_folder, dest)
                print(f"    saved (originality ratio {orig['ratio']}, longest run {orig['longestRun']})")
                return True, []
        for e in errors:
            print(f"    ✗ {e}")
        feedback = "Your previous attempt had these problems; fix all of them:\n- " + "\n- ".join(errors) + "\n"
    return False, errors


def pick_slugs(args) -> list[str]:
    downloaded = {p.stem for p in RAW_PROBLEMS.glob("*.json")}
    if args.only:
        return [args.only]
    core = [p["slug"] for p in load_core_set()]
    index = load_json(RAW_PROBLEMS.parent / "index.json", [])
    order = core + [p["slug"] for p in index if p["slug"] not in set(core)]
    order += sorted(downloaded - set(order))
    failed = load_json(FAILED, {})
    todo = []
    for slug in order:
        if slug not in downloaded or is_complete(slug):
            continue
        if slug in failed and not args.resume:
            continue
        if args.topic:
            raw = load_json(RAW_PROBLEMS / f"{slug}.json", {})
            core_row = next((p for p in load_core_set() if p["slug"] == slug), None)
            stations = [core_row["topic"]] if core_row else stations_for_tags([t["slug"] for t in raw.get("topicTags") or []])
            if args.topic not in stations:
                continue
        todo.append(slug)
    return todo[: args.batch] if args.batch else todo


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--batch", type=int, default=50, help="max problems this run (default 50, 0 = all)")
    ap.add_argument("--topic", choices=STATION_SLUGS, help="only problems on this roadmap station")
    ap.add_argument("--only", help="(re)generate one problem by slug, even if it exists")
    ap.add_argument("--resume", action="store_true", help="also retry problems listed in pipeline/failed.json")
    ap.add_argument("--model", default=DEFAULT_MODEL)
    ap.add_argument("--no-fallback", action="store_true", help="disable the server-side refusal fallback")
    ap.add_argument("--dry-run", action="store_true", help="only list what would be generated")
    args = ap.parse_args()

    slugs = pick_slugs(args)
    print(f"{len(slugs)} problem(s) to generate with {args.model}")
    if args.dry_run:
        print("\n".join(slugs))
        return
    if not slugs:
        return
    import anthropic  # imported late so --dry-run works without the SDK

    client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY (or an `ant auth login` profile)
    usage = Usage(args.model)
    failed = load_json(FAILED, {})
    ok_count = 0
    started = time.time()
    for n, slug in enumerate(slugs, 1):
        print(f"[{n}/{len(slugs)}] {slug}")
        try:
            ok, errors = generate_one(client, args.model, slug, usage, not args.no_fallback)
        except KeyboardInterrupt:
            print("Interrupted.")
            break
        if ok:
            ok_count += 1
            failed.pop(slug, None)
        else:
            failed[slug] = {"errors": errors[:10], "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
            print("  → logged to pipeline/failed.json")
        write_json(FAILED, failed)
    print()
    print(f"Generated {ok_count}/{len(slugs)} in {time.time() - started:.0f}s")
    print(usage.summary())
    print("Next: python pipeline/build_index.py")
    sys.exit(0 if ok_count == len(slugs) else 1)


if __name__ == "__main__":
    main()
