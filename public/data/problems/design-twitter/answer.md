## Intuition

Each user's own posts are already in time order. A feed is the **k-way merge** of a few sorted lists (one per followed user), cut after 10 items. A heap merges sorted lists efficiently.

## Brute force idea

One global list of all posts. A feed walks it from the newest end, keeping posts by followed users until it has 10. O(total posts) per feed.

## Better idea

Posts stored per user. A feed gathers every post of every followed user, sorts by time, and keeps 10. O(P log P) for P gathered posts.

## Optimal idea

Per-user lists plus a heap seeded with each followed user's newest post; pop the newest, push that user's previous post, stop after 10. O(F + 10 log F) per feed.

## Dry run

Optimal solution, second `feed(1)` in Example 1:

| heap (time, post) | pop | feed |
|---|---|---|
| (2, 6) from user 2, (1, 5) from user 1 | 6 | [6] |
| (1, 5) | 5 | [6, 5] |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(total posts) per feed | O(total posts + follows) |
| Better | O(P log P) per feed, P = posts of followed users | O(total posts + follows) |
| Optimal | O(F + 10 log F) per feed | O(total posts + follows) |

## Common pitfalls

- Forgetting that users always see their own posts.
- Letting a user unfollow themselves.
- Sorting every post in the system for each feed.

## Similar problems

- Merge k Sorted Lists
- Design a Leaderboard
- Design a Food Rating System
