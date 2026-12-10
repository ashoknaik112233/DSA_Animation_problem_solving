# Brute force: backtracking that scans every ticket at every step
# Time: exponential worst case
# Space: O(E)


def solve(tickets):
    tickets = sorted(tickets)
    used = [False] * len(tickets)
    route = ["JFK"]

    def fly():
        if len(route) == len(tickets) + 1:
            return True
        for i, (src, dst) in enumerate(tickets):
            if not used[i] and src == route[-1]:
                used[i] = True
                route.append(dst)
                if fly():
                    return True
                route.pop()
                used[i] = False
        return False

    fly()
    return route


# ---- cases ----
cases = [{'input': {'tickets': [['JFK', 'AMS'], ['AMS', 'LIS'], ['LIS', 'JFK'], ['JFK', 'ROM']]},
  'expected': ['JFK', 'AMS', 'LIS', 'JFK', 'ROM']},
 {'input': {'tickets': [['JFK', 'SEA']]}, 'expected': ['JFK', 'SEA']},
 {'input': {'tickets': [['JFK', 'A'], ['JFK', 'D'], ['D', 'JFK']]},
  'expected': ['JFK', 'D', 'JFK', 'A']}]
