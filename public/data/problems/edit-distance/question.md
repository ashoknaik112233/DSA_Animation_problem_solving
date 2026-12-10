A spell-checker measures how far a typed word is from a dictionary word. One edit is **inserting**, **deleting** or **replacing** a single letter.

Given `word1` and `word2`, return the fewest edits that turn `word1` into `word2`.

### Examples

**Example 1**
Input: `word1 = "plan"`, `word2 = "pain"`
Output: `2`
Why: replace l → a and a → i.

**Example 2**
Input: `word1 = "dog"`, `word2 = "dig"`
Output: `1`

**Example 3**
Input: `word1 = ""`, `word2 = "ab"`
Output: `2`

### Constraints

- Both words have at most 500 lowercase letters.
