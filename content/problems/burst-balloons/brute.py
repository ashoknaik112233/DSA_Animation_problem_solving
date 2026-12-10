# Brute force: try every bursting order
# Time: O(n!)
# Space: O(n)


def solve(nums):
    def best(balloons):
        top = 0
        for i in range(len(balloons)):
            left = balloons[i - 1] if i > 0 else 1
            right = balloons[i + 1] if i + 1 < len(balloons) else 1
            rest = balloons[:i] + balloons[i + 1:]
            top = max(top, left * balloons[i] * right + best(rest))
        return top

    return best(list(nums))


# ---- cases ----
cases = [{'input': {'nums': [2, 4, 3]}, 'expected': 33},
 {'input': {'nums': [1, 5]}, 'expected': 10},
 {'input': {'nums': [5]}, 'expected': 5}]
