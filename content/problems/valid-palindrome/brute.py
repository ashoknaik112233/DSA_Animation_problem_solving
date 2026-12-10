# Brute force: build the cleaned text and a reversed copy, then compare
# Time: O(n)
# Space: O(n)  (two extra copies)


def solve(s):
    cleaned = []
    for ch in s:
        if ch.isalnum():
            cleaned.append(ch.lower())
    reversed_copy = []
    for i in range(len(cleaned) - 1, -1, -1):
        reversed_copy.append(cleaned[i])
    for i in range(len(cleaned)):
        if cleaned[i] != reversed_copy[i]:
            return False
    return True


# ---- cases ----
cases = [
    {"input": {"s": "Never odd, or even!"}, "expected": True},
    {"input": {"s": "Step on a cat"}, "expected": False},
    {"input": {"s": ".,!"}, "expected": True},
]
