## Intuition

Using every ticket once is an **Eulerian path**. Greedily taking the alphabetically smallest ticket works except when it leads into a dead end too early, so the trip must be able to recover from that.

## Brute force idea

Backtracking over the sorted list of tickets: at each airport try every unused ticket leaving it, in order, and undo on failure. The first complete trip is the answer. Each step scans all tickets: O(E²) per path, exponential in the worst case.

## Better idea

Same backtracking, but with a sorted destination list per airport so only the tickets leaving the current airport are tried; remove a destination while it is used and put it back on failure.

## Optimal idea

Hierholzer's algorithm: walk greedily along the smallest remaining ticket; when an airport has no tickets left, add it to the route. The route, reversed, is the answer. Each ticket is used once: O(E log E) for the sort.

## Dry run

Optimal solution on Example 3 (stack of airports):

| stack | action | route |
|---|---|---|
| JFK | fly to A | – |
| JFK A | A stuck → add | A |
| JFK | fly to D | A |
| JFK D | fly to JFK | A |
| JFK D JFK | stuck → add, then D, then JFK | A JFK D JFK |

Reversed: JFK D JFK A.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | exponential worst case | O(E) |
| Better | exponential worst case, far fewer checks per step | O(E) |
| Optimal | O(E log E) | O(E) |

## Common pitfalls

- Greedy smallest-first without recovering from dead ends.
- Forgetting that the same ticket can appear twice.
- Forgetting to reverse the Hierholzer route.

## Similar problems

- Valid Arrangement of Pairs
- Cracking the Safe
- Course Schedule II
