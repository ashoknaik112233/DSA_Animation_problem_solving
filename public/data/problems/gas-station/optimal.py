# Optimal: one pass, reset the start when the tank goes negative
# Time: O(n)
# Space: O(1)


def solve(gas, cost):
    total = tank = start = 0
    for i in range(len(gas)):
        diff = gas[i] - cost[i]
        total += diff
        tank += diff
        if tank < 0:
            start = i + 1
            tank = 0
    return start if total >= 0 else -1


# ---- cases ----
cases = [{'input': {'gas': [4, 1, 5, 2], 'cost': [3, 3, 2, 4]}, 'expected': 2},
 {'input': {'gas': [2, 3], 'cost': [3, 3]}, 'expected': -1},
 {'input': {'gas': [5], 'cost': [4]}, 'expected': 0}]
