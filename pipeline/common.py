"""Shared paths and helpers for the Code Flow content pipeline."""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "raw"
RAW_PROBLEMS = RAW / "problems"
CONTENT = ROOT / "content" / "problems"
PUBLIC_DATA = ROOT / "public" / "data"
PIPELINE = ROOT / "pipeline"
LEVELS = ("brute", "better", "optimal")
REQUIRED_FILES = ("meta.json", "question.md", "answer.md", "brute.py", "better.py", "optimal.py")

# The roadmap, in order. Slugs are used in URLs and in meta.json "topics".
STATIONS = [
    ("arrays-hashing", "Arrays & Hashing", "Count, look up and group in O(1) with hash maps and sets."),
    ("two-pointers", "Two Pointers", "Walk inward or side by side to avoid nested loops."),
    ("sliding-window", "Sliding Window", "Grow and shrink a window instead of re-scanning."),
    ("stack", "Stack", "Last in, first out: matching, monotonic order, undo."),
    ("binary-search", "Binary Search", "Halve the search space every step."),
    ("linked-list", "Linked List", "Rewire pointers; fast and slow runners."),
    ("trees", "Trees", "Recursion on left and right; DFS and BFS."),
    ("tries", "Tries", "Prefix trees for words and autocomplete."),
    ("heap", "Heap", "Always know the smallest or largest so far."),
    ("backtracking", "Backtracking", "Choose, explore, un-choose."),
    ("graphs", "Graphs", "BFS, DFS, topological order, shortest paths."),
    ("dp", "Dynamic Programming", "Reuse answers to smaller subproblems."),
    ("greedy", "Greedy", "Take the locally best step and prove it is safe."),
    ("intervals", "Intervals", "Sort by start, then merge or sweep."),
    ("math", "Math & Geometry", "Matrices, number tricks and simulation."),
    ("bit-manipulation", "Bit Manipulation", "XOR, masks and shifts."),
]
STATION_SLUGS = [s[0] for s in STATIONS]

# LeetCode topic tag slug -> roadmap station (first match wins, in tag order).
TAG_TO_STATION = {
    "hash-table": "arrays-hashing",
    "array": "arrays-hashing",
    "string": "arrays-hashing",
    "counting": "arrays-hashing",
    "prefix-sum": "arrays-hashing",
    "matrix": "math",
    "two-pointers": "two-pointers",
    "sliding-window": "sliding-window",
    "stack": "stack",
    "monotonic-stack": "stack",
    "queue": "stack",
    "binary-search": "binary-search",
    "linked-list": "linked-list",
    "tree": "trees",
    "binary-tree": "trees",
    "binary-search-tree": "trees",
    "trie": "tries",
    "heap-priority-queue": "heap",
    "backtracking": "backtracking",
    "graph": "graphs",
    "breadth-first-search": "graphs",
    "depth-first-search": "graphs",
    "union-find": "graphs",
    "topological-sort": "graphs",
    "shortest-path": "graphs",
    "dynamic-programming": "dp",
    "memoization": "dp",
    "greedy": "greedy",
    "sorting": "intervals",
    "line-sweep": "intervals",
    "math": "math",
    "geometry": "math",
    "simulation": "math",
    "bit-manipulation": "bit-manipulation",
}
# Specific tags beat generic ones such as "array" or "string".
_GENERIC = {"array", "string", "hash-table", "sorting", "math", "counting", "simulation", "matrix", "prefix-sum"}


def stations_for_tags(tag_slugs: list[str]) -> list[str]:
    specific = [TAG_TO_STATION[t] for t in tag_slugs if t in TAG_TO_STATION and t not in _GENERIC]
    generic = [TAG_TO_STATION[t] for t in tag_slugs if t in TAG_TO_STATION and t in _GENERIC]
    out: list[str] = []
    for s in specific + generic:
        if s not in out:
            out.append(s)
    return out[:3]


def load_json(path: Path, default=None):
    if not path.exists():
        return default
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(path: Path, data, indent: int | None = 2) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")


def load_core_set() -> list[dict]:
    return load_json(PIPELINE / "core_set.json", [])


def is_complete(slug: str) -> bool:
    folder = CONTENT / slug
    return all((folder / f).exists() for f in REQUIRED_FILES)


# ------------------------------------------------------------- validation

STEP_BUDGET = 2000


def run_solution(path: Path, timeout: float = 5.0) -> dict:
    """Run a solution in a subprocess against its own cases."""
    try:
        proc = subprocess.run(
            [sys.executable, "-I", str(PIPELINE / "runner.py"), str(path)],
            capture_output=True,
            text=True,
            timeout=timeout,
        )
    except subprocess.TimeoutExpired:
        return {"error": f"timed out after {timeout:.0f}s", "cases": []}
    if proc.returncode != 0 or not proc.stdout.strip():
        return {"error": (proc.stderr or "no output").strip()[-500:], "cases": []}
    return json.loads(proc.stdout.strip().splitlines()[-1])


def validate_folder(folder: Path) -> list[str]:
    """Return a list of problems (empty list = valid)."""
    problems: list[str] = []
    for f in REQUIRED_FILES:
        if not (folder / f).exists():
            problems.append(f"missing {f}")
    if problems:
        return problems
    meta = load_json(folder / "meta.json", {})
    for key in ("id", "title", "slug", "difficulty", "topics", "pattern", "leetcodeUrl"):
        if key not in meta:
            problems.append(f"meta.json: missing {key}")
    expected_by_case: list = []
    for level in LEVELS:
        path = folder / f"{level}.py"
        src = path.read_text(encoding="utf-8")
        if not re.search(r"^#\s*Time:", src, re.M) or not re.search(r"^#\s*Space:", src, re.M):
            problems.append(f"{level}.py: header must state '# Time:' and '# Space:'")
        report = run_solution(path)
        if report.get("error"):
            problems.append(f"{level}.py: {report['error']}")
        cases = report.get("cases", [])
        if level == "brute":
            expected_by_case = [c.get("output") for c in cases]
        for c in cases:
            tag = f"{level}.py case {c['index']}"
            if c.get("error"):
                problems.append(f"{tag}: {c['error']}")
            elif not c.get("passed"):
                problems.append(f"{tag}: wrong output {json.dumps(c.get('output'))[:120]}")
            if c.get("stopped"):
                problems.append(f"{tag}: trace stopped ({c['stopped']}) after {c['steps']} steps - use a smaller case")
            elif c.get("steps", 0) > STEP_BUDGET:
                problems.append(f"{tag}: {c['steps']} steps exceeds the {STEP_BUDGET} animation budget")
            if c.get("traceError"):
                problems.append(f"{tag}: error while tracing {c['traceError']}")
        if level != "brute" and len(cases) != len(expected_by_case):
            problems.append(f"{level}.py: number of cases differs from brute.py")
    notes = folder / "notes.json"
    if notes.exists():
        try:
            data = json.loads(notes.read_text(encoding="utf-8"))
            assert isinstance(data, dict)
        except Exception as exc:  # noqa: BLE001
            problems.append(f"notes.json: invalid ({exc})")
    return problems


# ------------------------------------------------------------ originality

def _strip_html(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    for a, b in (("&nbsp;", " "), ("&lt;", "<"), ("&gt;", ">"), ("&amp;", "&"), ("&quot;", '"'), ("&#39;", "'")):
        text = text.replace(a, b)
    return text


def normalise_words(text: str) -> list[str]:
    text = _strip_html(text).lower()
    text = re.sub(r"[`*_#>\[\]()|]", " ", text)
    return re.findall(r"[a-z0-9]+", text)


def longest_shared_run(a: list[str], b: list[str]) -> int:
    """Length of the longest run of consecutive words shared by a and b."""
    best = 0
    prev = [0] * (len(b) + 1)
    for i in range(1, len(a) + 1):
        cur = [0] * (len(b) + 1)
        ai = a[i - 1]
        for j in range(1, len(b) + 1):
            if ai == b[j - 1]:
                cur[j] = prev[j - 1] + 1
                if cur[j] > best:
                    best = cur[j]
        prev = cur
    return best


def originality_report(rewritten: str, original_html: str) -> dict:
    import difflib

    a = normalise_words(rewritten)
    b = normalise_words(original_html)
    ratio = difflib.SequenceMatcher(None, " ".join(a), " ".join(b), autojunk=False).ratio()
    shingles_a = {tuple(a[i : i + 8]) for i in range(max(0, len(a) - 7))}
    shingles_b = {tuple(b[i : i + 8]) for i in range(max(0, len(b) - 7))}
    shingle = len(shingles_a & shingles_b) / max(1, len(shingles_a))
    run = longest_shared_run(a, b)
    return {"ratio": round(ratio, 3), "shingle8": round(shingle, 3), "longestRun": run,
            "ok": ratio <= 0.5 and run < 12 and shingle <= 0.15}
