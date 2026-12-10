Two judges each produced a **sorted** list of scores. You need the median of all scores together.

Given sorted lists `a` and `b`, return the median of their combined values (the average of the two middle values when the total count is even). Aim for O(log(m + n)).

### Examples

**Example 1**
Input: `a = [1, 4, 9]`, `b = [2, 6]`
Output: `4.0`
Why: combined `[1, 2, 4, 6, 9]`.

**Example 2**
Input: `a = [3, 8]`, `b = [5, 10]`
Output: `6.5`
Why: combined `[3, 5, 8, 10]`; middle values 5 and 8.

**Example 3**
Input: `a = []`, `b = [7]`
Output: `7.0`

### Constraints

- Each list has up to 1000 values; together at least one value.
