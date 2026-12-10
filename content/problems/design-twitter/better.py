# Better: posts per user; gather, sort and cut to 10
# Time: O(P log P) per feed, P = posts of followed users
# Space: O(total posts + follows)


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
            people = follows.get(user, set()) | {user}
            gathered = []
            for p in people:
                gathered.extend(posts.get(p, []))
            gathered.sort(reverse=True)
            out.append([pid for _, pid in gathered[:10]])
    return out


# ---- cases ----
cases = [{'input': {'ops': ['post', 'feed', 'follow', 'post', 'feed', 'unfollow', 'feed'],
            'args': [[1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]},
  'expected': [None, [5], None, None, [6, 5], None, [5]]},
 {'input': {'ops': ['post', 'post', 'feed'], 'args': [[3, 1], [3, 2], [3]]},
  'expected': [None, None, [2, 1]]},
 {'input': {'ops': ['follow', 'feed'], 'args': [[1, 1], [1]]}, 'expected': [None, []]}]
