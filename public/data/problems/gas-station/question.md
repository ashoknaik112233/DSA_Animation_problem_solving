A delivery van drives a circular route of gas stations. Station `i` gives `gas[i]` litres, and driving to the next station uses `cost[i]` litres. The van starts with an empty tank.

Return the index of a station from which the van can complete the whole loop, or `-1` if none works. (If one exists, it is unique.)

### Examples

**Example 1**
Input: `gas = [4, 1, 5, 2]`, `cost = [3, 3, 2, 4]`
Output: `2`

**Example 2**
Input: `gas = [2, 3]`, `cost = [3, 3]`
Output: `-1`

**Example 3**
Input: `gas = [5]`, `cost = [4]`
Output: `0`

### Constraints

- Up to 10⁵ stations; amounts between 0 and 10⁴.
