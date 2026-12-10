## Intuition

The bracket that must close next is always the **most recently opened** one that is still open. "Most recent first" is exactly what a stack gives us: push on open, pop on close, and check that the popped opener matches.

## Brute force idea

A valid string always contains an adjacent pair `()`, `[]` or `{}`. Repeatedly delete such pairs until nothing changes; the string was valid exactly when it ends up empty. Each round is O(n) and there can be O(n) rounds, so O(n²).

## Better idea

Use a stack of opening brackets. For a closing bracket, check with an explicit `if / elif` chain that the top of the stack is its partner. This is O(n) time and O(n) space.

## Optimal idea

The complexity is already optimal at the better level; there is no natural asymptotic middle step for this problem, so the last step is about doing less work per character:

- strings of odd length are rejected immediately;
- instead of the opener, push the **closing bracket we expect** (`(` pushes `)`), so a closing character just has to equal the popped value – one comparison, no type-by-type branches;
- a closing bracket on an empty stack fails at once.

## Dry run

Optimal solution on `s = "{[()()]}"`:

| ch | action | stack after |
|---|---|---|
| { | push `}` | } |
| [ | push `]` | } ] |
| ( | push `)` | } ] ) |
| ) | pop `)` – matches | } ] |
| ( | push `)` | } ] ) |
| ) | pop `)` – matches | } ] |
| ] | pop `]` – matches | } |
| } | pop `}` – matches | (empty) → `True` |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n²) | O(n) |
| Better | O(n) | O(n) |
| Optimal | O(n), fewer comparisons and early exits | O(n) |

## Common pitfalls

- Forgetting to check that the stack is empty at the end (`"(("` would pass).
- Popping from an empty stack when the string starts with a closing bracket.
- Only counting brackets: `"([)]"`-style interleavings have balanced counts but are invalid.

## Similar problems

- Generate Parentheses
- Longest Valid Parentheses
- Minimum Remove to Make Valid Parentheses
- Valid Parenthesis String
