#!/usr/bin/env python3
"""Download the problem list and free problem details into raw/ (git-ignored).

    python pipeline/fetch.py                   # list + every free problem (slow, resumable)
    python pipeline/fetch.py --limit 50        # list + the next 50 missing problems
    python pipeline/fetch.py --only two-sum    # one problem
    python pipeline/fetch.py --core            # only the core interview set
    python pipeline/fetch.py --list-only       # just raw/index.json

Politeness: one requests.Session, no login or cookies, 2-3 s delay plus
random jitter between calls, exponential backoff on 429/403 (30 s, 60 s,
120 s, then skip and log to raw/fetch_errors.json). Files that already
exist are skipped, so the script can be stopped and restarted at any time.

The raw text is never committed or published: only pipeline/generate.py
reads it, to rewrite each problem in original wording.
"""

from __future__ import annotations

import argparse
import json
import random
import sys
import time

import requests

from common import RAW, RAW_PROBLEMS, load_core_set, load_json, write_json

LIST_URL = "https://leetcode.com/api/problems/all/"
GRAPHQL_URL = "https://leetcode.com/graphql"
BACKOFF = (30, 60, 120)
DIFFICULTY = {1: "Easy", 2: "Medium", 3: "Hard"}

QUERY = """
query questionData($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
    title
    titleSlug
    difficulty
    isPaidOnly
    content
    exampleTestcases
    hints
    topicTags { name slug }
  }
}
"""


def polite_sleep() -> None:
    time.sleep(2.0 + random.random() + random.uniform(0, 0.75))


def make_session() -> requests.Session:
    s = requests.Session()
    s.headers.update(
        {
            "User-Agent": "code-flow-content-pipeline/1.0 (educational, low-rate)",
            "Accept": "application/json",
            "Referer": "https://leetcode.com/problemset/",
        }
    )
    return s


def request_with_backoff(session: requests.Session, method: str, url: str, **kwargs) -> requests.Response | None:
    for attempt in range(len(BACKOFF) + 1):
        try:
            resp = session.request(method, url, timeout=30, **kwargs)
        except requests.RequestException as exc:
            print(f"  network error: {exc}")
            resp = None
        if resp is not None and resp.status_code == 200:
            return resp
        status = resp.status_code if resp is not None else "network"
        if attempt == len(BACKOFF) or (resp is not None and resp.status_code not in (429, 403, 500, 502, 503, 504)):
            print(f"  giving up ({status})")
            return None
        wait = BACKOFF[attempt]
        print(f"  got {status}; waiting {wait}s before retry {attempt + 1}/{len(BACKOFF)}")
        time.sleep(wait)
    return None


def fetch_index(session: requests.Session) -> list[dict]:
    print("Fetching problem list …")
    resp = request_with_backoff(session, "GET", LIST_URL)
    if resp is None:
        sys.exit("Could not download the problem list.")
    data = resp.json()
    rows = []
    for pair in data.get("stat_status_pairs", []):
        stat = pair["stat"]
        submitted = stat.get("total_submitted") or 0
        rows.append(
            {
                "id": int(stat["frontend_question_id"]),
                "title": stat["question__title"],
                "slug": stat["question__title_slug"],
                "difficulty": DIFFICULTY.get(pair["difficulty"]["level"], "Medium"),
                "paidOnly": bool(pair.get("paid_only")),
                "acRate": round(100 * (stat.get("total_acs") or 0) / submitted, 1) if submitted else None,
                "url": f"https://leetcode.com/problems/{stat['question__title_slug']}/",
            }
        )
    rows.sort(key=lambda r: r["id"])
    write_json(RAW / "index.json", rows)
    print(f"Saved {len(rows)} problems to raw/index.json")
    return rows


def fetch_problem(session: requests.Session, slug: str) -> bool:
    payload = {"operationName": "questionData", "variables": {"titleSlug": slug}, "query": QUERY}
    resp = request_with_backoff(session, "POST", GRAPHQL_URL, json=payload)
    if resp is None:
        return False
    question = (resp.json().get("data") or {}).get("question")
    if not question or not question.get("content"):
        print("  no content (paid-only or removed)")
        return False
    write_json(RAW_PROBLEMS / f"{slug}.json", question)
    return True


def log_error(slug: str, reason: str) -> None:
    path = RAW / "fetch_errors.json"
    errors = load_json(path, {})
    errors[slug] = {"reason": reason, "at": time.strftime("%Y-%m-%dT%H:%M:%S")}
    write_json(path, errors)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--limit", type=int, help="fetch at most N missing problems")
    ap.add_argument("--only", help="fetch a single problem by slug")
    ap.add_argument("--core", action="store_true", help="only the core interview set (pipeline/core_set.json)")
    ap.add_argument("--list-only", action="store_true", help="only refresh raw/index.json")
    ap.add_argument("--refresh-list", action="store_true", help="re-download raw/index.json even if present")
    args = ap.parse_args()

    RAW_PROBLEMS.mkdir(parents=True, exist_ok=True)
    session = make_session()

    if args.only:
        if (RAW_PROBLEMS / f"{args.only}.json").exists():
            print("Already downloaded.")
            return
        ok = fetch_problem(session, args.only)
        print("saved" if ok else "failed")
        if not ok:
            log_error(args.only, "fetch failed")
        return

    index = load_json(RAW / "index.json")
    if index is None or args.refresh_list:
        index = fetch_index(session)
        polite_sleep()
    if args.list_only:
        return

    core = [p["slug"] for p in load_core_set()]
    by_slug = {p["slug"]: p for p in index}
    if args.core:
        order = [s for s in core if s in by_slug]
    else:
        # core interview set first, then everything else by number
        order = core + [p["slug"] for p in index if p["slug"] not in set(core)]
    todo = [s for s in order if s in by_slug and not by_slug[s]["paidOnly"] and not (RAW_PROBLEMS / f"{s}.json").exists()]
    if args.limit:
        todo = todo[: args.limit]
    print(f"{len(todo)} problems to fetch")
    for n, slug in enumerate(todo, 1):
        print(f"[{n}/{len(todo)}] {slug}")
        if not fetch_problem(session, slug):
            log_error(slug, "fetch failed after retries")
        polite_sleep()
    print("Done.")


if __name__ == "__main__":
    main()
