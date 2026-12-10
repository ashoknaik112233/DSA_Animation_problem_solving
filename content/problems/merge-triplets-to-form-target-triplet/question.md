A merge takes two triplets and keeps the **larger** value in each position: merging `[2, 5, 3]` and `[1, 7, 4]` gives `[2, 7, 4]`. You may merge any of the given `triplets` as often as you like.

Return `True` if you can end up with exactly `target`.

### Examples

**Example 1**
Input: `triplets = [[1,4,2],[3,2,1],[2,4,5],[1,1,3]]`, `target = [3,4,3]`
Output: `True`
Why: merge [1,4,2], [3,2,1] and [1,1,3].

**Example 2**
Input: `triplets = [[5,1,1],[1,2,3]]`, `target = [4,2,3]`
Output: `False`

**Example 3**
Input: `triplets = [[2,3,4]]`, `target = [2,3,4]`
Output: `True`

### Constraints

- Up to 10⁵ triplets with values up to 1000.
