# Brute force: recursion over one- and two-digit groups
# Time: O(2^n)
# Space: O(n)


def solve(s):
    def ways(i):
        if i == len(s):
            return 1
        if s[i] == "0":
            return 0
        total = ways(i + 1)
        if i + 1 < len(s) and 10 <= int(s[i:i + 2]) <= 26:
            total += ways(i + 2)
        return total

    return ways(0)


# ---- cases ----
cases = [{'input': {'s': '1213'}, 'expected': 5},
 {'input': {'s': '06'}, 'expected': 0},
 {'input': {'s': '10'}, 'expected': 1}]
