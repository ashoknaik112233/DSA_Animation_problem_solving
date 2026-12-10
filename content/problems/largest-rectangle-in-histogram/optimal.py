# Optimal: increasing stack of bar indices
# Time: O(n)
# Space: O(n)


def solve(heights):
    stack = []
    best = 0
    bars = heights + [0]
    for i, h in enumerate(bars):
        while stack and bars[stack[-1]] > h:
            top = stack.pop()
            left = stack[-1] if stack else -1
            best = max(best, bars[top] * (i - left - 1))
        stack.append(i)
    return best


# ---- cases ----
cases = [{'input': {'heights': [3, 1, 4, 5, 2, 2]}, 'expected': 8},
 {'input': {'heights': [2, 2]}, 'expected': 4},
 {'input': {'heights': [6]}, 'expected': 6}]
