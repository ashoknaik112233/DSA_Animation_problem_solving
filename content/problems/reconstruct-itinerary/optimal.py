# Optimal: Hierholzer's algorithm with reverse-sorted stacks
# Time: O(E log E)
# Space: O(E)
from collections import defaultdict


def solve(tickets):
    dests = defaultdict(list)
    for src, dst in sorted(tickets, reverse=True):
        dests[src].append(dst)
    stack, route = ["JFK"], []
    while stack:
        if dests[stack[-1]]:
            stack.append(dests[stack[-1]].pop())
        else:
            route.append(stack.pop())
    return route[::-1]


# ---- cases ----
cases = [{'input': {'tickets': [['JFK', 'AMS'], ['AMS', 'LIS'], ['LIS', 'JFK'], ['JFK', 'ROM']]},
  'expected': ['JFK', 'AMS', 'LIS', 'JFK', 'ROM']},
 {'input': {'tickets': [['JFK', 'SEA']]}, 'expected': ['JFK', 'SEA']},
 {'input': {'tickets': [['JFK', 'A'], ['JFK', 'D'], ['D', 'JFK']]},
  'expected': ['JFK', 'D', 'JFK', 'A']}]
