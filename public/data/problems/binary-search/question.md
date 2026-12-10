A librarian is hunting for a call number on a shelf where every book is already in increasing order.

Given a list `nums` of **distinct** integers sorted in increasing order and an integer `target`, return the index of `target` in `nums`, or `-1` if it is not there. Aim for O(log n) time.

### Examples

**Example 1**
Input: `nums = [-7, -2, 0, 4, 9, 15, 21, 30]`, `target = 21`
Output: `6`

**Example 2**
Input: `nums = [1, 3, 5, 8]`, `target = 6`
Output: `-1`
Why: 6 would sit between 5 and 8, but it is not on the shelf.

**Example 3**
Input: `nums = [11]`, `target = 11`
Output: `0`

### Constraints

- The list holds between 1 and 10⁴ numbers, all distinct and sorted ascending.
- Every value and the target lie between -10⁴ and 10⁴.
