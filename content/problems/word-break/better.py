# Better: the same recursion with a memo on the start index
# Time: O(n * W * L)
# Space: O(n)


def solve(s, wordDict):
    memo = {}

    def can(i):
        if i == len(s):
            return True
        if i not in memo:
            memo[i] = any(s.startswith(w, i) and can(i + len(w)) for w in wordDict)
        return memo[i]

    return can(0)


# ---- cases ----
cases = [{'input': {'s': 'sunflower', 'wordDict': ['sun', 'flow', 'flower', 'er']}, 'expected': True},
 {'input': {'s': 'dogs', 'wordDict': ['dog', 'do', 'g']}, 'expected': False},
 {'input': {'s': 'aaaa', 'wordDict': ['a', 'aa']}, 'expected': True}]
