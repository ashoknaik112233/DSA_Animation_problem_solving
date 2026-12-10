A social network is a set of people, each with a list of friends. Make a **deep copy** of the network: new people objects with the same values and the same friend links, sharing nothing with the original.

You are given one `node` of a connected undirected graph (or `None` for an empty graph). Each node has a `val` (1 to n) and a list of `neighbors`. Return the matching node of the copy.

In the examples the graph is shown as an adjacency list: entry `i` lists the neighbours of the node with value `i + 1`, and `node` is the node with value 1.

### Examples

**Example 1**
Input: `adj = [[2, 4], [1, 3], [2, 4], [1, 3]]`
Output: `[[2, 4], [1, 3], [2, 4], [1, 3]]`
Why: a square 1–2–3–4–1, copied exactly.

**Example 2**
Input: `adj = [[]]`
Output: `[[]]`

**Example 3**
Input: `adj = []`
Output: `[]`

### Constraints

- Up to 100 nodes with distinct values; no self-loops or repeated edges.
