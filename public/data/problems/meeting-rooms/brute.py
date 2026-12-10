# Brute force: mark every minute on a timeline
# Time: O(total meeting length)
# Space: O(total meeting length)


def solve(intervals):
    busy = set()
    for start, end in intervals:
        for minute in range(start, end):
            if minute in busy:
                return False
            busy.add(minute)
    return True


# ---- cases ----
cases = [{'input': {'intervals': [[7, 10], [2, 4]]}, 'expected': True},
 {'input': {'intervals': [[1, 5], [4, 8]]}, 'expected': False},
 {'input': {'intervals': []}, 'expected': True}]
