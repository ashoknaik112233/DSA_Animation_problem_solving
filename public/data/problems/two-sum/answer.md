## Intuition

For every number `x` we are really asking one question: *have I already seen `target - x`?* The whole problem is about answering that question quickly. Scanning the list again costs O(n); a sorted order lets us steer two pointers; a hash map answers it in O(1).

## Brute force idea

Try every pair `(i, j)` with `i < j` and check whether `nums[i] + nums[j] == target`. There are about n²/2 pairs, so this is O(n²) time but needs no extra memory.

## Better idea

Sort the **positions** by their values (we must keep the original indices). Then put one pointer at the smallest value and one at the largest:

- if the sum is too small, move the left pointer right (a bigger value);
- if it is too large, move the right pointer left;
- if it matches, return the two original positions.

Sorting costs O(n log n) and the walk is O(n). This is the classic middle step: we trade a sort for not checking every pair.

## Optimal idea

Walk through the list once and keep a dictionary `seen` from value → index. For each `x` at position `i`, compute `need = target - x`. If `need` is already in `seen`, the answer is `[seen[need], i]`. Otherwise store `x`. Each lookup is O(1) on average, so the whole thing is a single O(n) pass.

## Dry run

Optimal solution on `nums = [4, 9, 1, 6]`, `target = 7`:

| i | x | need = 7 - x | need in seen? | seen after |
|---|---|---|---|---|
| 0 | 4 | 3 | no | {4: 0} |
| 1 | 9 | -2 | no | {4: 0, 9: 1} |
| 2 | 1 | 6 | no | {4: 0, 9: 1, 1: 2} |
| 3 | 6 | 1 | **yes → index 2** | return `[2, 3]` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(1) |
| Better | O(n log n) | O(n) |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Storing the value *before* checking it: with `target = 8` and `x = 4`, you would pair 4 with itself.
- Sorting the values directly and losing the original indices.
- Returning the values instead of the positions.

## Similar problems

- Two Sum II – Input Array Is Sorted
- 3Sum
- 4Sum
- Two Sum IV – Input Is a BST
