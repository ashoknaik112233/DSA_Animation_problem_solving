# Better: memoise on the balloons still standing
# Time: O(n^2 * 2^n)
# Space: O(2^n)


def solve(nums):
    memo = {}

    def best(balloons):
        if balloons in memo:
            return memo[balloons]
        top = 0
        for i in range(len(balloons)):
            left = balloons[i - 1] if i > 0 else 1
            right = balloons[i + 1] if i + 1 < len(balloons) else 1
            top = max(top, left * balloons[i] * right + best(balloons[:i] + balloons[i + 1:]))
        memo[balloons] = top
        return top

    return best(tuple(nums))


# ---- cases ----
cases = [{'input': {'nums': [2, 4, 3]}, 'expected': 33},
 {'input': {'nums': [1, 5]}, 'expected': 10},
 {'input': {'nums': [5]}, 'expected': 5}]
