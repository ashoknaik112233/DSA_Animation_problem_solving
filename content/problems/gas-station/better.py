# Better: start right after the lowest running balance
# Time: O(n)
# Space: O(n)


def solve(gas, cost):
    balance = []
    running = 0
    for g, c in zip(gas, cost):
        running += g - c
        balance.append(running)
    if running < 0:
        return -1
    lowest = min(range(len(balance)), key=lambda i: balance[i])
    return (lowest + 1) % len(gas)


# ---- cases ----
cases = [{'input': {'gas': [4, 1, 5, 2], 'cost': [3, 3, 2, 4]}, 'expected': 2},
 {'input': {'gas': [2, 3], 'cost': [3, 3]}, 'expected': -1},
 {'input': {'gas': [5], 'cost': [4]}, 'expected': 0}]
