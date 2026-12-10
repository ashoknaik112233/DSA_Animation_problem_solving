# Brute force: try every word as the next piece
# Time: exponential in the worst case
# Space: O(n)


def solve(s, wordDict):
    def can(i):
        if i == len(s):
            return True
        for w in wordDict:
            if s.startswith(w, i) and can(i + len(w)):
                return True
        return False

    return can(0)


# ---- cases ----
cases = [{'input': {'s': 'sunflower', 'wordDict': ['sun', 'flow', 'flower', 'er']}, 'expected': True},
 {'input': {'s': 'dogs', 'wordDict': ['dog', 'do', 'g']}, 'expected': False},
 {'input': {'s': 'aaaa', 'wordDict': ['a', 'aa']}, 'expected': True}]
