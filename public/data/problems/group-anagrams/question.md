A librarian is sorting word cards into piles so that every pile holds words spelled with exactly the same letters.

Given a list of lowercase strings `strs`, group together the strings that are rearrangements of one another and return the groups as a list of lists. Words with no partner form a group of their own. The groups, and the words inside each group, may come in any order.

### Examples

**Example 1**
Input: `strs = ["stop", "pots", "rat", "tops", "art", "cab"]`
Output: `[["stop", "pots", "tops"], ["rat", "art"], ["cab"]]`
Why: `stop`, `pots` and `tops` share the letters o, p, s, t; `rat` and `art` share a, r, t.

**Example 2**
Input: `strs = ["dusty", "night", "study", "thing"]`
Output: `[["dusty", "study"], ["night", "thing"]]`

**Example 3**
Input: `strs = ["x"]`
Output: `[["x"]]`

### Constraints

- There are between 1 and 10⁴ strings.
- Each string has between 0 and 100 characters.
- Only the letters `a` to `z` are used.
