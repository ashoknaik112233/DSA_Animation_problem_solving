# Brute force: plain recursion
# Time: O(2^n)
# Space: O(n) recursion


def solve(cost):
    n = len(cost)

    def best(i):
        if i >= n:
            return 0
        return cost[i] + min(best(i + 1), best(i + 2))

    return min(best(0), best(1))


# ---- cases ----
cases = [{'input': {'cost': [4, 9, 3, 8, 2]}, 'expected': 9},
 {'input': {'cost': [5, 1]}, 'expected': 1},
 {'input': {'cost': [2, 2, 2, 2]}, 'expected': 4}]
