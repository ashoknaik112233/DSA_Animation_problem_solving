"""Code Flow line tracer.

Runs a solution module's ``solve(**kwargs)`` under ``sys.settrace`` and
records one step per executed line, with a JSON-friendly snapshot of the
locals *after* that line ran.  The same file is used in two places:

* in the browser, inside Pyodide (see ``pyWorker.ts``);
* in ``pipeline/validate.py``, to check that every solution fits the
  animation budget.

Public entry points: ``trace_json(code, input_json, case_index, prelude)``
and ``inspect_json(code)``; both return JSON strings.

``prelude`` is optional Python that runs first in the same namespace but is
never traced (it is compiled under another file name). The browser uses it
for code a learner types: common imports, the problem's helper classes such
as ``ListNode``, and a ``solve`` wrapper around a LeetCode-style
``class Solution``. Running it separately keeps the learner's line numbers
exactly as they typed them.

Solution file contract
----------------------
* ``solve(...)`` - the function that is animated.
* ``cases = [{"input": {...kwargs}, "expected": ...}, ...]``.
* optional ``prepare(**kwargs) -> dict`` - turns JSON input into real
  arguments (for example a list into a ``ListNode`` chain).  Not traced.
* optional ``finalize(result)`` - turns the result back into JSON.  Not traced.
* optional ``normalize(value)`` - canonical form used when comparing the
  output with ``expected`` (for example sorting an "any order" answer).
"""

import inspect
import json
import math
import sys
import time

MAX_STEPS = 2000
MAX_SECONDS = 3.0
MAX_ITEMS = 120
MAX_DICT = 80
MAX_STR = 240
MAX_DEPTH = 6
FILENAME = "<solution>"
SKIP_NAMES = {"self", "cls"}


class TraceLimit(BaseException):
    """Raised inside the traced code to stop it. BaseException so that a
    solution's own ``except Exception`` cannot swallow it."""

    def __init__(self, kind):
        super().__init__(kind)
        self.kind = kind


# ---------------------------------------------------------------- snapshots


class _Snap:
    def __init__(self):
        self.seen = set()

    def obj_id(self, obj):
        # id() is stable while the object is alive, so a node keeps the same
        # id across steps and the front end can animate it.
        return id(obj) % 2**52

    def value(self, v, depth=0):
        if v is None:
            return {"k": "none"}
        if isinstance(v, bool):
            return {"k": "bool", "v": v}
        if isinstance(v, int):
            if abs(v) > 2**53:
                return {"k": "int", "v": str(v)}
            return {"k": "int", "v": v}
        if isinstance(v, float):
            if math.isnan(v) or math.isinf(v):
                return {"k": "float", "v": repr(v)}
            return {"k": "float", "v": v}
        if isinstance(v, str):
            if len(v) > MAX_STR:
                return {"k": "str", "v": v[:MAX_STR], "more": len(v) - MAX_STR}
            return {"k": "str", "v": v}
        if depth >= MAX_DEPTH:
            return {"k": "other", "py": type(v).__name__, "repr": "…"}
        tname = type(v).__name__
        if isinstance(v, (list, tuple)) or tname == "deque":
            items = list(v)
            out = {
                "k": "list",
                "py": "tuple" if isinstance(v, tuple) else ("deque" if tname == "deque" else "list"),
                "items": [self.value(x, depth + 1) for x in items[:MAX_ITEMS]],
            }
            if len(items) > MAX_ITEMS:
                out["more"] = len(items) - MAX_ITEMS
            return out
        if isinstance(v, (set, frozenset)):
            try:
                items = sorted(v)
            except TypeError:
                items = list(v)
            out = {"k": "set", "py": tname, "items": [self.value(x, depth + 1) for x in items[:MAX_ITEMS]]}
            if len(items) > MAX_ITEMS:
                out["more"] = len(items) - MAX_ITEMS
            return out
        if isinstance(v, dict):
            entries = list(v.items())
            out = {
                "k": "dict",
                "py": tname,
                "entries": [[self.value(a, depth + 1), self.value(b, depth + 1)] for a, b in entries[:MAX_DICT]],
            }
            if len(entries) > MAX_DICT:
                out["more"] = len(entries) - MAX_DICT
            return out
        if hasattr(v, "__dict__") and not inspect.isroutine(v) and not inspect.isclass(v) and not inspect.ismodule(v):
            oid = self.obj_id(v)
            if oid in self.seen:
                return {"k": "ref", "py": tname, "id": oid}
            self.seen.add(oid)
            fields = {}
            for name, fv in list(vars(v).items())[:12]:
                if name.startswith("_"):
                    continue
                fields[name] = self.value(fv, depth + 1)
            return {"k": "obj", "py": tname, "id": oid, "fields": fields}
        r = repr(v)
        if len(r) > MAX_STR:
            r = r[:MAX_STR] + "…"
        return {"k": "other", "py": tname, "repr": r}


def _keep_local(name, value):
    if name.startswith("__") or name in SKIP_NAMES:
        return False
    if inspect.ismodule(value) or inspect.isclass(value):
        return False
    if inspect.isroutine(value):
        return False
    return True


def snapshot_locals(frame):
    snap = _Snap()
    out = {}
    for name, value in list(frame.f_locals.items()):
        if _keep_local(name, value):
            out[name] = snap.value(value)
    return out


def _short_repr(v):
    try:
        r = repr(v)
    except Exception:  # pragma: no cover - defensive
        r = "?"
    return r if len(r) <= 24 else r[:21] + "…"


def _frame_label(frame):
    code = frame.f_code
    names = code.co_varnames[: code.co_argcount + code.co_kwonlyargcount]
    parts = []
    for n in names:
        if n in SKIP_NAMES:
            continue
        if n in frame.f_locals:
            parts.append(f"{n}={_short_repr(frame.f_locals[n])}")
    label = f"{code.co_name}({', '.join(parts)})"
    return label if len(label) <= 60 else label[:57] + "…)"


# ------------------------------------------------------------------- tracer


class Tracer:
    def __init__(self, max_steps=MAX_STEPS, max_seconds=MAX_SECONDS):
        self.max_steps = max_steps
        self.max_seconds = max_seconds
        self.steps = []
        self.pending = {}  # frame id -> line about to run
        self.frames = []  # active traced frames (outermost first)
        self.frame_ids = {}
        self.entry = {}  # frame id -> locals at call time (the arguments)
        self.start = 0.0
        self.counter = 0

    def _fid(self, frame):
        key = id(frame)
        if key not in self.frame_ids:
            self.counter += 1
            self.frame_ids[key] = self.counter
        return self.frame_ids[key]

    def _check(self):
        if len(self.steps) >= self.max_steps:
            raise TraceLimit("steps")
        if time.perf_counter() - self.start > self.max_seconds:
            raise TraceLimit("time")

    def _emit(self, frame, line, event, return_value=None, has_return=False):
        self._check()
        step = {
            "line": line,
            "event": event,
            "depth": max(0, len(self.frames) - 1),
            "frame": self._fid(frame),
            "fn": frame.f_code.co_name,
            "stack": [_frame_label(f) for f in self.frames],
            "locals": snapshot_locals(frame),
        }
        if has_return:
            step["returnValue"] = _Snap().value(return_value)
        entry = self.entry.pop(id(frame), None)
        if entry is not None:
            step["before"] = entry
        self.steps.append(step)

    def global_trace(self, frame, event, arg):
        if event != "call":
            return None
        code = frame.f_code
        if code.co_filename != FILENAME or code.co_name.startswith("<"):
            return None
        # A traced caller is in the middle of a line: show the call.
        if self.frames:
            caller = self.frames[-1]
            line = self.pending.get(id(caller))
            if line is not None:
                self._emit(caller, line, "call")
        self.frames.append(frame)
        self.entry[id(frame)] = snapshot_locals(frame)
        return self.local_trace

    def local_trace(self, frame, event, arg):
        key = id(frame)
        if event == "line":
            prev = self.pending.get(key)
            if prev is not None:
                self._emit(frame, prev, "line")
            self.pending[key] = frame.f_lineno
        elif event == "return":
            prev = self.pending.pop(key, None)
            line = prev if prev is not None else frame.f_lineno
            # ``arg`` is None both for "return None" and for an exception
            # unwinding; that's fine for display purposes.
            self._emit(frame, line, "return", arg, True)
            if self.frames and self.frames[-1] is frame:
                self.frames.pop()
            self.frame_ids.pop(key, None)
            self.entry.pop(key, None)
        return self.local_trace


# -------------------------------------------------------------- module load


PRELUDE_FILENAME = "<prelude>"


def load_module(code, prelude=None):
    ns = {"__name__": "solution"}
    if prelude:
        exec(compile(prelude, PRELUDE_FILENAME, "exec"), ns)  # noqa: S102
    compiled = compile(code, FILENAME, "exec")
    exec(compiled, ns)  # noqa: S102 - running our own solution files
    if not callable(ns.get("solve")):
        raise ValueError("The code does not define solve(...) or a class Solution with a method")
    return ns


def solve_params(ns):
    sig = inspect.signature(ns["solve"])
    return [p.name for p in sig.parameters.values() if p.name not in SKIP_NAMES]


def _jsonable(v):
    try:
        json.dumps(v)
        return v
    except TypeError:
        if isinstance(v, (set, frozenset, tuple)):
            return [_jsonable(x) for x in v]
        if isinstance(v, list):
            return [_jsonable(x) for x in v]
        if isinstance(v, dict):
            return {str(k): _jsonable(x) for k, x in v.items()}
        return repr(v)


def outputs_match(ns, result, expected):
    norm = ns.get("normalize")
    a, b = _jsonable(result), _jsonable(expected)
    if callable(norm):
        try:
            return norm(a) == norm(b)
        except Exception:
            return False
    return a == b


def _load_error(exc):
    line = getattr(exc, "lineno", None)
    if line is None:
        tb = exc.__traceback__
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == FILENAME:
                line = tb.tb_lineno
            tb = tb.tb_next
    return {"type": type(exc).__name__, "message": str(exc), "line": line}


def run_trace(code, kwargs, expected=None, has_expected=False, max_steps=MAX_STEPS, max_seconds=MAX_SECONDS, prelude=None):
    """Trace one call. Returns a plain dict (see types.ts TraceResult)."""
    out = {"steps": [], "stopped": None, "error": None, "output": None, "passed": None}
    try:
        ns = load_module(code, prelude)
    except BaseException as exc:  # noqa: BLE001
        out["error"] = _load_error(exc)
        return out
    out["params"] = solve_params(ns)
    try:
        args = dict(kwargs)
        if callable(ns.get("prepare")):
            args = ns["prepare"](**args)
    except BaseException as exc:  # noqa: BLE001
        out["error"] = {"type": type(exc).__name__, "message": f"Could not prepare input: {exc}", "line": None}
        return out

    tracer = Tracer(max_steps, max_seconds)
    tracer.start = time.perf_counter()
    result = None
    old = sys.gettrace()
    sys.settrace(tracer.global_trace)
    try:
        result = ns["solve"](**args)
    except TraceLimit as lim:
        out["stopped"] = lim.kind
    except BaseException as exc:  # noqa: BLE001
        tb = exc.__traceback__
        line = None
        while tb is not None:
            if tb.tb_frame.f_code.co_filename == FILENAME:
                line = tb.tb_lineno
            tb = tb.tb_next
        out["error"] = {"type": type(exc).__name__, "message": str(exc), "line": line}
    finally:
        sys.settrace(old)
    out["steps"] = tracer.steps
    out["durationMs"] = round((time.perf_counter() - tracer.start) * 1000, 1)
    if out["stopped"] is None and out["error"] is None:
        final = result
        if callable(ns.get("finalize")):
            final = ns["finalize"](result)
        out["output"] = _jsonable(final)
        if has_expected:
            out["passed"] = bool(outputs_match(ns, final, expected))
    return out


def trace_json(code, input_json=None, case_index=0, prelude=None):
    """Browser entry point. ``input_json`` overrides the case input."""
    expected, has_expected = None, False
    if input_json:
        kwargs = json.loads(input_json)
        if not isinstance(kwargs, dict):
            return json.dumps({"steps": [], "error": {"type": "InputError", "message": "Input must be a JSON object of arguments", "line": None}})
    else:
        try:
            ns = load_module(code, prelude)
        except BaseException as exc:  # noqa: BLE001
            return json.dumps({"steps": [], "stopped": None, "output": None, "passed": None, "error": _load_error(exc)})
        cases = ns.get("cases") or []
        if not cases:
            return json.dumps({"steps": [], "error": {"type": "InputError", "message": "No cases defined", "line": None}})
        case = cases[min(case_index, len(cases) - 1)]
        kwargs = case["input"]
        if "expected" in case:
            expected, has_expected = case["expected"], True
    return json.dumps(run_trace(code, kwargs, expected, has_expected, prelude=prelude))


def inspect_json(code):
    try:
        ns = load_module(code)
    except BaseException as exc:  # noqa: BLE001
        return json.dumps({"error": f"{type(exc).__name__}: {exc}"})
    cases = [{"input": _jsonable(c.get("input", {})), "expected": _jsonable(c.get("expected"))} for c in ns.get("cases") or []]
    return json.dumps({"params": solve_params(ns), "cases": cases})


if __name__ == "__main__":  # pragma: no cover - manual use
    path = sys.argv[1]
    idx = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    with open(path, encoding="utf-8") as fh:
        res = json.loads(trace_json(fh.read(), None, idx))
    print(f"steps={len(res['steps'])} stopped={res.get('stopped')} error={res.get('error')} output={res.get('output')} passed={res.get('passed')}")
