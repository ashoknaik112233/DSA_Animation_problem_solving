# Brute force: one global post list, scanned from the newest end
# Time: O(total posts) per feed
# Space: O(total posts + follows)


def solve(ops, args):
    posts = []
    follows = {}
    out = []
    for op, a in zip(ops, args):
        if op == "post":
            posts.append((a[0], a[1]))
            out.append(None)
        elif op == "follow":
            follows.setdefault(a[0], set()).add(a[1])
            out.append(None)
        elif op == "unfollow":
            follows.get(a[0], set()).discard(a[1])
            out.append(None)
        else:
            user = a[0]
            feed = []
            for author, pid in reversed(posts):
                if author == user or author in follows.get(user, set()):
                    feed.append(pid)
                    if len(feed) == 10:
                        break
            out.append(feed)
    return out


# ---- cases ----
cases = [{'input': {'ops': ['post', 'feed', 'follow', 'post', 'feed', 'unfollow', 'feed'],
            'args': [[1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]},
  'expected': [None, [5], None, None, [6, 5], None, [5]]},
 {'input': {'ops': ['post', 'post', 'feed'], 'args': [[3, 1], [3, 2], [3]]},
  'expected': [None, None, [2, 1]]},
 {'input': {'ops': ['follow', 'feed'], 'args': [[1, 1], [1]]}, 'expected': [None, []]}]
