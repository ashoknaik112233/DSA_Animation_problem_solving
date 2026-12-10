A traveller found a pile of used plane `tickets`, each `[from, to]`. They all belong to one trip that started at `"JFK"` and used every ticket exactly once.

Rebuild the trip as a list of airports. If several trips are possible, return the one that comes first in **alphabetical order** (compare the lists airport by airport).

### Examples

**Example 1**
Input: `tickets = [["JFK","AMS"],["AMS","LIS"],["LIS","JFK"],["JFK","ROM"]]`
Output: `["JFK","AMS","LIS","JFK","ROM"]`

**Example 2**
Input: `tickets = [["JFK","SEA"]]`
Output: `["JFK","SEA"]`

**Example 3**
Input: `tickets = [["JFK","A"],["JFK","D"],["D","JFK"]]`
Output: `["JFK","D","JFK","A"]`
Why: going to A first is alphabetically smaller, but it is a dead end with tickets left over.

### Constraints

- Up to 300 tickets; airport codes are uppercase; at least one valid trip exists.
