An airline network has `n` cities (`0` to `n - 1`) and one-way `flights`, each `[from, to, price]`. You want to travel from `src` to `dst` with **at most `k` stops** in between.

Return the cheapest price, or `-1` if no such route exists.

### Examples

**Example 1**
Input: `n = 4`, `flights = [[0,1,100],[1,2,100],[2,3,100],[0,2,500],[1,3,600]]`, `src = 0`, `dst = 3`, `k = 1`
Output: `600`
Why: 0 → 2 → 3 costs 600 with one stop; 0 → 1 → 2 → 3 is cheaper but needs two stops.

**Example 2**
Same flights, `k = 2`
Output: `300`

**Example 3**
Same flights, `k = 0`
Output: `-1`

### Constraints

- Up to 100 cities; prices between 1 and 10 000; `0 ≤ k < n`.
