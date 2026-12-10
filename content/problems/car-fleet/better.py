# Better: sort from the front, stack of fleet arrival times
# Time: O(n log n)
# Space: O(n)


def solve(target, position, speed):
    cars = sorted(zip(position, speed), reverse=True)
    stack = []
    for pos, spd in cars:
        time = (target - pos) / spd
        if not stack or time > stack[-1]:
            stack.append(time)
    return len(stack)


# ---- cases ----
cases = [{'input': {'target': 20, 'position': [14, 0, 10, 6, 2], 'speed': [2, 4, 2, 1, 5]}, 'expected': 3},
 {'input': {'target': 10, 'position': [4], 'speed': [2]}, 'expected': 1},
 {'input': {'target': 12, 'position': [0, 6], 'speed': [3, 1]}, 'expected': 1}]
