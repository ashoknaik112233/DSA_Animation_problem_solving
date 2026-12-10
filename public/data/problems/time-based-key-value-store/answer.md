## Intuition

For each key we keep its history as a list of `(timestamp, value)` that is already **sorted by time**, because sets arrive in time order. A `get` is then "find the last timestamp ≤ t": binary search.

## Brute force idea

Store every `(key, value, time)` in one list. A `get` scans the whole list for the best matching entry. O(total entries) per get.

## Better idea

Keep a dictionary from key to its own history and scan **that** history backwards until a timestamp ≤ t appears. O(history of that key) per get.

## Optimal idea

Same per-key history, but binary-search it for the rightmost timestamp ≤ t. O(log n) per get, O(1) per set.

## Dry run

Optimal solution on Example 1:

| op | history of `mode` | result |
|---|---|---|
| set dark @2 | (2,dark) | None |
| get @3 | – | last ≤ 3 is 2 → dark |
| set light @6 | (2,dark) (6,light) | None |
| get @5 | – | dark |
| get @9 | – | light |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) per get | O(n) |
| Better | O(k) per get, k = history length of that key | O(n) |
| Optimal | O(1) per set, O(log n) per get | O(n) |

## Common pitfalls

- Returning the value with the closest timestamp instead of the largest one that is ≤ t.
- Forgetting keys that were never set.
- Using `bisect_left` with value comparisons that mix timestamps and strings.

## Similar problems

- Snapshot Array
- Stock Price Fluctuation
- Online Election
