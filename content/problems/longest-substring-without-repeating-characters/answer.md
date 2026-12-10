## Intuition

Think of a **window** `[left, right]` that always contains distinct characters. Extend it to the right one character at a time; when the new character is already inside, the window must give up everything up to and including the earlier copy. The answer is the widest window ever seen.

## Brute force idea

Check every substring `s[i..j]`: walk through it with a set and see whether a character repeats. There are O(n²) substrings and each check is O(n), so O(n³) in total.

## Better idea

Sliding window with a set. Move `right` forward; while `s[right]` is already in the window, remove `s[left]` and move `left` forward. Each character enters and leaves the window at most once, so this is O(n) – but `left` may crawl one step at a time.

## Optimal idea

Remember the **last index** of every character. When `s[right]` was last seen at position `p` inside the window, jump `left` straight to `p + 1` with `left = max(left, p + 1)`. The `max` matters: an old position from before the window must never move `left` backwards (try `"abba"`). One pass, O(n).

## Dry run

Optimal solution on `s = "abba"`:

| right | ch | last[ch] before | left after | window | best |
|---|---|---|---|---|---|
| 0 | a | – | 0 | a | 1 |
| 1 | b | – | 0 | ab | 2 |
| 2 | b | 1 | 2 | b | 2 |
| 3 | a | 0 | **2** (max keeps it) | ba | 2 |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n³) | O(min(n, alphabet)) |
| Better | O(n) – up to 2n steps | O(min(n, alphabet)) |
| Optimal | O(n) – exactly n steps | O(min(n, alphabet)) |

## Common pitfalls

- Moving `left` to `last[ch] + 1` without `max(...)`, which can move it backwards.
- Measuring the window as `right - left` instead of `right - left + 1`.
- Forgetting the empty string, whose answer is 0.

## Similar problems

- Longest Repeating Character Replacement
- Minimum Window Substring
- Longest Substring with At Most K Distinct Characters
- Permutation in String
