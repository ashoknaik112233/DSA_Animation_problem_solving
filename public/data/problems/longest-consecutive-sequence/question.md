A shelf of numbered tickets got shuffled. You want to know the longest unbroken streak of ticket numbers you still hold.

Given an unsorted list of integers `nums`, return the length of the longest run of **consecutive integers** (like `4, 5, 6, 7`) that can be formed from its values. Order in the list does not matter and duplicates count once. Aim for O(n) time.

### Examples

**Example 1**
Input: `nums = [9, 1, 4, 7, 3, 2, 8]`
Output: `4`
Why: `1, 2, 3, 4` is the longest run; `7, 8, 9` has only three.

**Example 2**
Input: `nums = [5, 5, 6, 20]`
Output: `2`
Why: duplicates count once: `5, 6`.

**Example 3**
Input: `nums = []`
Output: `0`

### Constraints

- Up to 10⁵ numbers, each between -10⁹ and 10⁹.
