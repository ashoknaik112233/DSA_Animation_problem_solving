A signal is sent from server `k` in a network of `n` servers (numbered `1` to `n`). Each entry `[u, v, w]` of `times` is a one-way link: the signal takes `w` time units from `u` to `v`.

Return how long it takes until **every** server has received the signal, or `-1` if some server never does.

### Examples

**Example 1**
Input: `times = [[1,2,4],[1,3,1],[3,2,2],[2,4,1]]`, `n = 4`, `k = 1`
Output: `4`
Why: server 2 is reached at time 3 (via 3) and server 4 at time 4.

**Example 2**
Input: `times = [[1,2,1]]`, `n = 2`, `k = 2`
Output: `-1`

**Example 3**
Input: `times = [[1,2,5]]`, `n = 2`, `k = 1`
Output: `5`

### Constraints

- `1 ≤ n ≤ 100`; up to 6000 links; times between 0 and 100.
