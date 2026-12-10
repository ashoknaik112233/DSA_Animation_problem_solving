You are given `n` nodes labelled `0` to `n - 1` and a list of undirected `edges`. Decide whether they form a valid **tree**: everything connected and no loops.

### Examples

**Example 1**
Input: `n = 5`, `edges = [[0,1],[0,2],[0,3],[1,4]]`
Output: `True`

**Example 2**
Input: `n = 5`, `edges = [[0,1],[1,2],[2,3],[1,3],[1,4]]`
Output: `False`
Why: 1–2–3–1 is a loop.

**Example 3**
Input: `n = 4`, `edges = [[0,1],[1,2],[2,0]]`
Output: `False`
Why: 0–1–2 is a loop and node 3 is not connected.

### Constraints

- `1 ≤ n ≤ 2000`; no self-loops or repeated edges.
