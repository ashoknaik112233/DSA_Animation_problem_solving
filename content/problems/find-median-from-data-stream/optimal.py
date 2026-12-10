# Optimal: max-heap for the low half, min-heap for the high half
# Time: O(log n) per add, O(1) per median
# Space: O(n)
import heapq


def solve(ops, args):
    low, high = [], []
    out = []
    for op, a in zip(ops, args):
        if op == "add":
            heapq.heappush(low, -a[0])
            heapq.heappush(high, -heapq.heappop(low))
            if len(high) > len(low):
                heapq.heappush(low, -heapq.heappop(high))
            out.append(None)
        elif len(low) > len(high):
            out.append(float(-low[0]))
        else:
            out.append((-low[0] + high[0]) / 2)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['add', 'add', 'median', 'add', 'median'], 'args': [[5], [15], [], [1], []]},
  'expected': [None, None, 10.0, None, 5.0]},
 {'input': {'ops': ['add', 'median', 'add', 'median'], 'args': [[-4], [], [-2], []]},
  'expected': [None, -4.0, None, -3.0]},
 {'input': {'ops': ['add', 'add', 'add', 'add', 'median'], 'args': [[6], [2], [9], [4], []]},
  'expected': [None, None, None, None, 5.0]}]
