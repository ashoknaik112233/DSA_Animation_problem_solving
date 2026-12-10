# Brute force: simulate the loop from every station
# Time: O(n^2)
# Space: O(1)


def solve(gas, cost):
    n = len(gas)
    for start in range(n):
        tank = 0
        for k in range(n):
            i = (start + k) % n
            tank += gas[i] - cost[i]
            if tank < 0:
                break
        else:
            return start
    return -1


# ---- cases ----
cases = [{'input': {'gas': [4, 1, 5, 2], 'cost': [3, 3, 2, 4]}, 'expected': 2},
 {'input': {'gas': [2, 3], 'cost': [3, 3]}, 'expected': -1},
 {'input': {'gas': [5], 'cost': [4]}, 'expected': 0}]
