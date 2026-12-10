## Intuition

A subtree is identical to `sub` exactly when its **serialisation** (with markers for missing children) equals `sub`'s serialisation. So the tree question becomes "is one string inside another?".

## Brute force idea

For every node of `root`, run a full "same tree" comparison against `sub`. O(m·n).

## Better idea

Serialise both trees in pre-order with `#` for empty children and a separator before every value (so `2` does not match inside `12`), then use the language's substring search. Usually fast, but not guaranteed linear.

## Optimal idea

Same serialisation, but search with **KMP**, which never re-reads characters. O(m + n) time and space.

## Dry run

Serialisations for Example 1:

| tree | string |
|---|---|
| sub | `,4,1,#,#,2,#,#` |
| root | `,3,4,1,#,#,2,#,#,5,#,#` |

The `sub` string appears inside the `root` string → `True`.

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(m * n) | O(h) |
| Better | O(m + n) to serialise, search is fast in practice | O(m + n) |
| Optimal | O(m + n) | O(m + n) |

## Common pitfalls

- Serialising without empty-child markers: different shapes collide.
- No separator before values: `2` would match the end of `12`.
- Stopping at a node whose value matches but whose subtree differs.

## Similar problems

- Same Tree
- Count Univalue Subtrees
- Find Duplicate Subtrees
