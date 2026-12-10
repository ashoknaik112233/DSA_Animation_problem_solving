# Optimal: sort from the front, remember only the slowest time
# Time: O(n log n)
# Space: O(1) besides the sort
def solve(target, position, speed):
    order = sorted(range(len(position)), key=lambda i: -position[i])
    fleets = 0
    slowest = 0.0
    for i in order:
        time = (target - position[i]) / speed[i]
        if time > slowest:
            fleets += 1
            slowest = time
    return fleets


# ---- cases ----
cases = [{'input': {'target': 20, 'position': [14, 0, 10, 6, 2], 'speed': [2, 4, 2, 1, 5]}, 'expected': 3},
 {'input': {'target': 10, 'position': [4], 'speed': [2]}, 'expected': 1},
 {'input': {'target': 12, 'position': [0, 6], 'speed': [3, 1]}, 'expected': 1}]
