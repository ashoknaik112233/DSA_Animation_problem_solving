A tiny social app lets users post short messages and follow each other. A user's **feed** shows the 10 most recent posts made by themselves or anyone they follow, newest first.

Support `post(user, postId)`, `follow(a, b)`, `unfollow(a, b)` and `feed(user)`. `solve(ops, args)` returns the feed list for each `feed` call and `None` for the other calls.

### Examples

**Example 1**
Input: `ops = ["post", "feed", "follow", "post", "feed", "unfollow", "feed"]`, `args = [[1, 5], [1], [1, 2], [2, 6], [1], [1, 2], [1]]`
Output: `[None, [5], None, None, [6, 5], None, [5]]`

**Example 2**
Input: `ops = ["post", "post", "feed"]`, `args = [[3, 1], [3, 2], [3]]`
Output: `[None, None, [2, 1]]`

**Example 3**
Input: `ops = ["follow", "feed"]`, `args = [[1, 1], [1]]`
Output: `[None, []]`

### Constraints

- Up to 3·10⁴ calls; user ids and post ids are positive and post ids are unique.
