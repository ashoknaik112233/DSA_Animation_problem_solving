# Optimal: bottom-up over prefixes, only real word lengths
# Time: O(n * distinct lengths * L)
# Space: O(n)


def solve(s, wordDict):
    words = set(wordDict)
    lengths = sorted({len(w) for w in words})
    ok = [True] + [False] * len(s)
    for i in range(1, len(s) + 1):
        for k in lengths:
            if k > i:
                break
            if ok[i - k] and s[i - k:i] in words:
                ok[i] = True
                break
    return ok[len(s)]


# ---- cases ----
cases = [{'input': {'s': 'sunflower', 'wordDict': ['sun', 'flow', 'flower', 'er']}, 'expected': True},
 {'input': {'s': 'dogs', 'wordDict': ['dog', 'do', 'g']}, 'expected': False},
 {'input': {'s': 'aaaa', 'wordDict': ['a', 'aa']}, 'expected': True}]
