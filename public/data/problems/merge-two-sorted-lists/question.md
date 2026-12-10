Two queues of people are each ordered by ticket number. Merge them into **one** queue that is still ordered, reusing the same people (nodes).

Given the heads `a` and `b` of two sorted linked lists, return the head of the merged sorted list.

### Examples

**Example 1**
Input: `a = [2, 5, 9]`, `b = [1, 5, 6, 12]`
Output: `[1, 2, 5, 5, 6, 9, 12]`

**Example 2**
Input: `a = []`, `b = [3]`
Output: `[3]`

**Example 3**
Input: `a = [], b = []`
Output: `[]`

### Constraints

- Each list has up to 50 nodes with values between -100 and 100, sorted ascending.
