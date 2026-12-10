A card player wants to arrange their `hand` into groups of `groupSize` cards, where each group is a run of **consecutive** values (like 4, 5, 6).

Return `True` if every card can be placed in such a group.

### Examples

**Example 1**
Input: `hand = [5, 1, 3, 2, 4, 6]`, `groupSize = 3`
Output: `True`
Why: [1, 2, 3] and [4, 5, 6].

**Example 2**
Input: `hand = [1, 1, 2, 3]`, `groupSize = 2`
Output: `False`

**Example 3**
Input: `hand = [7]`, `groupSize = 1`
Output: `True`

### Constraints

- Up to 10⁴ cards with values up to 10⁹.
