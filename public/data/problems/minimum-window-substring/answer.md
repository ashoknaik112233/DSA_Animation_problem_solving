## Intuition

Grow a window to the right until it covers `t`, then shrink it from the left as long as it still covers `t`. Every minimal window is seen at the moment just before shrinking would break it.

## Brute force idea

Check every substring: count its letters and test that it covers `t`. O(n²) substrings, each check O(n + |t|).

## Better idea

Sliding window with a count table; after each move, test coverage by comparing the window's counts with `t`'s counts for every needed letter. O(n · |alphabet of t|).

## Optimal idea

Keep `need[c]` (how many more `c` we still need) and one number `missing`. Adding a letter that was still needed lowers `missing`; when `missing == 0` the window is valid, so shrink while it stays valid, recording the shortest. Every check is O(1): O(n + |t|) total.

## Dry run

Optimal solution on `s = "aab"`, `t = "aa"`:

| right | char | missing | shrink | best |
|---|---|---|---|---|
| 0 | a | 1 | – | – |
| 1 | a | 0 | window `aa` valid; drop `a` → missing 1 | `aa` |
| 2 | b | 1 | – | `aa` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2 * (n + |t|)) | O(n) |
| Better | O(n * k) where k = distinct letters of t | O(k) |
| Optimal | O(n + |t|) | O(k) |

## Common pitfalls

- Ignoring repeats in `t` by using a set instead of counts.
- Recording the answer after shrinking past validity.
- Returning the whole string instead of `""` when no window exists.

## Similar problems

- Permutation in String
- Substring with Concatenation of All Words
- Smallest Range Covering Elements from K Lists
