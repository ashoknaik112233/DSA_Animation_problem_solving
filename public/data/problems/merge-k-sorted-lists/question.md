Several checkout lanes each print an ordered list of receipt numbers. Combine all lanes into **one** ordered list.

Given `lists`, a list of `k` sorted linked lists, merge them into one sorted linked list and return its head.

### Examples

**Example 1**
Input: `lists = [[1, 4, 7], [2, 3, 9], [5, 6]]`
Output: `[1, 2, 3, 4, 5, 6, 7, 9]`

**Example 2**
Input: `lists = [[], [8]]`
Output: `[8]`

**Example 3**
Input: `lists = []`
Output: `[]`

### Constraints

- Up to 10⁴ lists; at most 10⁴ nodes in total; each list is sorted ascending.
