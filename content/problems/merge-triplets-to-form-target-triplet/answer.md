## Intuition

Merging can only make values **bigger**. So any triplet with a value above the target in some position can never be used. Every other triplet is harmless, and merging all of them gives the best you can do.

## Brute force idea

Try every non-empty subset of triplets and merge it. O(2ⁿ).

## Better idea

For each of the three positions, search for a usable triplet that matches the target there. Three scans.

## Optimal idea

One pass: merge every usable triplet into a running result and compare it with the target at the end. O(n), O(1).

## Dry run

Optimal solution on Example 1:

| triplet | usable? | merged so far |
|---|---|---|
| [1,4,2] | yes | [1,4,2] |
| [3,2,1] | yes | [3,4,2] |
| [2,4,5] | no (5 > 3) | [3,4,2] |
| [1,1,3] | yes | [3,4,3] ✓ |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * 2^n) | O(1) |
| Better | O(3n) | O(1) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Using a triplet that exceeds the target in any position.
- Requiring a single triplet to match the whole target.
- Comparing only one position at a time without the usability check.

## Similar problems

- Maximum Number of Points with Cost
- Largest Number
- Gas Station
