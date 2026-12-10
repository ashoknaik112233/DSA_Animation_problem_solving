A conveyor belt carries parcels in a line. A sorting robot takes them in batches of `k` and puts each full batch back in **reverse** order; a final batch with fewer than `k` parcels stays as it is.

Given the `head` of a linked list and `k`, reverse the nodes of the list `k` at a time and return the new head. Only links may change.

### Examples

**Example 1**
Input: `head = [1, 2, 3, 4, 5, 6, 7]`, `k = 3`
Output: `[3, 2, 1, 6, 5, 4, 7]`

**Example 2**
Input: `head = [1, 2, 3, 4]`, `k = 2`
Output: `[2, 1, 4, 3]`

**Example 3**
Input: `head = [9, 8]`, `k = 3`
Output: `[9, 8]`

### Constraints

- Up to 5000 nodes; `1 ≤ k ≤` number of nodes.
