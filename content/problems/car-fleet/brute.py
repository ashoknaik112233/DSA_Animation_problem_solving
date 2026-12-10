# Brute force: compare every car with every car ahead of it
# Time: O(n^2)
# Space: O(n)


def solve(target, position, speed):
    n = len(position)
    times = [(target - position[i]) / speed[i] for i in range(n)]
    fleets = 0
    for i in range(n):
        leads = True
        for j in range(n):
            if position[j] > position[i] and times[j] >= times[i]:
                leads = False
                break
        if leads:
            fleets += 1
    return fleets


# ---- cases ----
cases = [{'input': {'target': 20, 'position': [14, 0, 10, 6, 2], 'speed': [2, 4, 2, 1, 5]}, 'expected': 3},
 {'input': {'target': 10, 'position': [4], 'speed': [2]}, 'expected': 1},
 {'input': {'target': 12, 'position': [0, 6], 'speed': [3, 1]}, 'expected': 1}]
