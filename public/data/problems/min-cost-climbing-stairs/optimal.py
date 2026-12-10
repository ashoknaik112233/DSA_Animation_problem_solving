# Optimal: loop from the top with two variables
# Time: O(n)
# Space: O(1)


def solve(cost):
    one = two = 0
    for i in range(len(cost) - 1, -1, -1):
        one, two = cost[i] + min(one, two), one
    return min(one, two)


# ---- cases ----
cases = [{'input': {'cost': [4, 9, 3, 8, 2]}, 'expected': 9},
 {'input': {'cost': [5, 1]}, 'expected': 1},
 {'input': {'cost': [2, 2, 2, 2]}, 'expected': 4}]
