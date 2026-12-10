"""Run one solution file against its own ``cases`` and print a JSON report.

Used by validate.py / generate.py inside a subprocess (with a timeout), so a
broken or slow solution can never hang the pipeline.

    python -I pipeline/runner.py path/to/optimal.py
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "src", "engine"))

import tracer  # noqa: E402


def main(path):
    with open(path, encoding="utf-8") as fh:
        code = fh.read()
    report = {"file": path, "cases": [], "error": None}
    try:
        ns = tracer.load_module(code)
    except BaseException as exc:  # noqa: BLE001
        report["error"] = f"{type(exc).__name__}: {exc}"
        print(json.dumps(report))
        return
    cases = ns.get("cases") or []
    if not 1 <= len(cases) <= 4:
        report["error"] = f"expected 2-3 cases, found {len(cases)}"
    for i, case in enumerate(cases):
        entry = {"index": i, "passed": False}
        try:
            args = dict(case["input"])
            if callable(ns.get("prepare")):
                args = ns["prepare"](**args)
            result = ns["solve"](**args)
            if callable(ns.get("finalize")):
                result = ns["finalize"](result)
            entry["output"] = tracer._jsonable(result)
            entry["passed"] = bool(tracer.outputs_match(ns, result, case["expected"]))
        except BaseException as exc:  # noqa: BLE001
            entry["error"] = f"{type(exc).__name__}: {exc}"
        traced = tracer.run_trace(code, case["input"], case.get("expected"), True)
        entry["steps"] = len(traced["steps"])
        entry["stopped"] = traced["stopped"]
        entry["traceError"] = traced["error"]
        entry["tracePassed"] = traced["passed"]
        report["cases"].append(entry)
    print(json.dumps(report))


if __name__ == "__main__":
    main(sys.argv[1])
