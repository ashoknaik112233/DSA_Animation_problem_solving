A circular conveyor belt carries numbered boxes in increasing order, but the camera started recording at a random point, so the list it saw is a sorted list **rotated** some number of times (for example `[4, 6, 9, 1, 2]`).

Given that list of **distinct** numbers, return its smallest value in O(log n) time.

### Examples

**Example 1**
Input: `nums = [15, 18, 22, 3, 7, 11]`
Output: `3`

**Example 2**
Input: `nums = [2, 4, 6, 8]`
Output: `2`
Why: rotated a full turn, so it is plainly sorted.

**Example 3**
Input: `nums = [5, 1]`
Output: `1`

### Constraints

- Between 1 and 5000 distinct numbers between -5000 and 5000.
