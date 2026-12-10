A chemist is looking for every combination of three readings that cancel out perfectly to a net charge of zero.

Given a list of integers `nums`, return every **distinct** triple of values `[a, b, c]` taken from three different positions such that `a + b + c == 0`. Two triples are the same if they contain the same values, so the answer must not repeat a triple. Triples, and the values inside them, may be listed in any order.

### Examples

**Example 1**
Input: `nums = [-2, 0, 3, -1, 1, 2]`
Output: `[[-2, -1, 3], [-2, 0, 2], [-1, 0, 1]]`
Why: these are the only three value-combinations that sum to zero.

**Example 2**
Input: `nums = [4, -4, 0, 4]`
Output: `[[-4, 0, 4]]`
Why: the two `4`s would give the same triple twice, so it is listed once.

**Example 3**
Input: `nums = [1, 2, -1]`
Output: `[]`
Why: the only possible triple sums to 2.

### Constraints

- The list holds between 3 and 3000 numbers.
- Each number lies between -10⁵ and 10⁵.
