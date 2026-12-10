# Better: recursion with a memo
# Time: O(n)
# Space: O(n)


def solve(s):
    memo = {len(s): 1}

    def ways(i):
        if i in memo:
            return memo[i]
        if s[i] == "0":
            return 0
        total = ways(i + 1)
        if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
            total += ways(i + 2)
        memo[i] = total
        return total

    return ways(0)


# ---- cases ----
cases = [{'input': {'s': '1213'}, 'expected': 5},
 {'input': {'s': '06'}, 'expected': 0},
 {'input': {'s': '10'}, 'expected': 1}]
