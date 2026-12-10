# Optimal: heap-merge the newest posts of each followed user
# Time: O(F + 10 log F) per feed
# Space: O(total posts + follows)
import heapq


def solve(ops, args):
    posts = {}
    follows = {}
    clock = 0
    out = []
    for op, a in zip(ops, args):
        if op == "post":
            clock += 1
            posts.setdefault(a[0], []).append((clock, a[1]))
            out.append(None)
        elif op == "follow":
            follows.setdefault(a[0], set()).add(a[1])
            out.append(None)
        elif op == "unfollow":
            follows.get(a[0], set()).discard(a[1])
            out.append(None)
        else:
            user = a[0]
            heap = []
            for p in follows.get(user, set()) | {user}:
                mine = posts.get(p, [])
                if mine:
                    t, pid = mine[-1]
                    heapq.heappush(heap, (-t, pid, p, len(mine) - 1))
            feed = []
            while heap and len(feed) < 10:
                _, pid, p, i = heapq.heappop(heap)
                feed.append(pid)
                if i > 0:
                    t, older = posts[p][i - 1]
                    heapq.heappush(heap, (-t, older, p, i - 1))
            out.append(feed)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['post', 'feed', 'follow', 'post', 'feed', 'unfollow', 'feed'],
            'args': [[1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]},
  'expected': [None, [5], None, None, [6, 5], None, [5]]},
 {'input': {'ops': ['post', 'post', 'feed'], 'args': [[3, 1], [3, 2], [3]]},
  'expected': [None, None, [2, 1]]},
 {'input': {'ops': ['follow', 'feed'], 'args': [[1, 1], [1]]}, 'expected': [None, []]}]
