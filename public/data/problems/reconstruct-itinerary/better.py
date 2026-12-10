# Better: backtracking over a sorted destination list per airport
# Time: exponential worst case, far fewer checks per step
# Space: O(E)
from collections import defaultdict


def solve(tickets):
    dests = defaultdict(list)
    for src, dst in sorted(tickets):
        dests[src].append(dst)
    route = ["JFK"]

    def fly():
        if len(route) == len(tickets) + 1:
            return True
        options = dests[route[-1]]
        for i in range(len(options)):
            dst = options.pop(i)
            route.append(dst)
            if fly():
                return True
            route.pop()
            options.insert(i, dst)
        return False

    fly()
    return route


# ---- cases ----
cases = [{'input': {'tickets': [['JFK', 'AMS'], ['AMS', 'LIS'], ['LIS', 'JFK'], ['JFK', 'ROM']]},
  'expected': ['JFK', 'AMS', 'LIS', 'JFK', 'ROM']},
 {'input': {'tickets': [['JFK', 'SEA']]}, 'expected': ['JFK', 'SEA']},
 {'input': {'tickets': [['JFK', 'A'], ['JFK', 'D'], ['D', 'JFK']]},
  'expected': ['JFK', 'D', 'JFK', 'A']}]
