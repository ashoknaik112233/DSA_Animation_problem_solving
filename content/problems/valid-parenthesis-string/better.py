# Better: memo on (position, open count)
# Time: O(n^2)
# Space: O(n^2)


def solve(s):
    memo = {}

    def ok(i, opened):
        if opened < 0:
            return False
        if i == len(s):
            return opened == 0
        if (i, opened) not in memo:
            ch = s[i]
            if ch == "(":
                memo[(i, opened)] = ok(i + 1, opened + 1)
            elif ch == ")":
                memo[(i, opened)] = ok(i + 1, opened - 1)
            else:
                memo[(i, opened)] = ok(i + 1, opened + 1) or ok(i + 1, opened - 1) or ok(i + 1, opened)
        return memo[(i, opened)]

    return ok(0, 0)


# ---- cases ----
cases = [{'input': {'s': '(*))'}, 'expected': True},
 {'input': {'s': '(()*'}, 'expected': True},
 {'input': {'s': '*)('}, 'expected': False}]
