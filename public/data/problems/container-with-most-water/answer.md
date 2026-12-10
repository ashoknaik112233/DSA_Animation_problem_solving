## Intuition

Area = width × shorter side. Starting with the widest pair (the two ends), the only way to possibly do better with a narrower pair is to find a **taller shorter side**. Moving the taller end inward can never help – the shorter end still caps the height while the width shrinks. So we always move the shorter end.

## Brute force idea

Evaluate every pair `(i, j)` and keep the maximum. O(n²) pairs.

## Better idea

There is no natural "half-way" algorithm for this problem, so the middle step is a **pruned brute force** that introduces the key bound. For a fixed left plank `i`, any partner `j` can hold at most `(j - i) * height[i]`. Scanning `j` from the far right inward, that bound only shrinks, so as soon as it cannot beat the best area found so far we stop scanning for this `i`. Worst case is still O(n²), but it skips many pairs – and the bound "the shorter side limits the area" is exactly the idea the optimal solution is built on.

## Optimal idea

Two pointers at both ends. Compute the area, record the best, then move the pointer at the **shorter** plank inward (if both are equal, moving either is fine). Each step discards one plank for good, so there are at most n − 1 steps: O(n).

## Dry run

Optimal solution on `height = [3, 7, 2, 6, 4, 8, 1, 5]`:

| left | right | heights | area | best | move |
|---|---|---|---|---|---|
| 0 | 7 | 3, 5 | 7 · 3 = 21 | 21 | left (3 < 5) |
| 1 | 7 | 7, 5 | 6 · 5 = 30 | 30 | right (5 < 7) |
| 1 | 6 | 7, 1 | 5 · 1 = 5 | 30 | right |
| 1 | 5 | 7, 8 | 4 · 7 = 28 | 30 | left |
| 2 | 5 | 2, 8 | 3 · 2 = 6 | 30 | left |
| 3 | 5 | 6, 8 | 2 · 6 = 12 | 30 | left |
| 4 | 5 | 4, 8 | 1 · 4 = 4 | 30 | left → pointers meet |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(1) |
| Better | O(n²) worst case, often far fewer pairs | O(1) |
| Optimal | O(n) | O(1) |

## Common pitfalls

- Moving the taller pointer: it can only lose area.
- Using the taller plank's height instead of the shorter one.
- Confusing this with Trapping Rain Water, which sums water over *all* gaps.

## Similar problems

- Trapping Rain Water
- Two Sum II – Input Array Is Sorted
- Boats to Save People
