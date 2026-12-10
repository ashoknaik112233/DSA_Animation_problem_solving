A word puzzle hides a word in a grid of letters. You may move **up, down, left or right** from letter to letter, but may not use the same cell twice.

Given a `board` and a `word`, return `True` if the word can be traced on the board.

### Examples

**Example 1**
Input: `board = [["s","e","a"],["t","r","m"]]`, `word = "star"`
Output: `False`
Why: there is no `a` next to the `t`.

**Example 2**
Input: `board = [["s","e","a"],["t","r","m"]]`, `word = "sear"`
Output: `False`

**Example 3**
Input: `board = [["s","e","a"],["t","r","m"]]`, `word = "ream"`
Output: `True`
Why: r (1,1) → e (0,1) → a (0,2) → m (1,2).

### Constraints

- Board up to 6 × 6; word length between 1 and 15.
