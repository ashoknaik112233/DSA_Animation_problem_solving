## Intuition

Each digit contributes one letter, chosen from its group. The answers are all ways to pick one letter per position: a tree with one level per digit.

## Brute force idea

Treat the choices like an odometer: an index per digit, rebuild the full string from the indices for every combination, then increment the odometer. O(n·4ⁿ).

## Better idea

Start with `[""]` and, for each digit, extend every partial string with each of the digit's letters. O(n·4ⁿ) time, but all partial strings of a level are stored.

## Optimal idea

Backtracking with one shared path: add a letter, recurse to the next digit, remove the letter. Only finished strings are stored: O(n) working memory.

## Dry run

Optimal solution on `"28"`:

| path | next digit | choices |
|---|---|---|
| a | 8 | at, au, av |
| b | 8 | bt, bu, bv |
| c | 8 | ct, cu, cv |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n * 4^n) | O(n) |
| Better | O(n * 4^n) | O(4^n) partial strings |
| Optimal | O(n * 4^n) | O(n) working memory |

## Common pitfalls

- Returning `[""]` for empty input.
- Forgetting that 7 and 9 have four letters.
- Building strings with repeated concatenation in a language where that is quadratic.

## Similar problems

- Generate Parentheses
- Combinations
- Binary Watch
