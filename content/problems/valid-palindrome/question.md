A sign painter wants to check whether a slogan reads the same forwards and backwards once spaces, punctuation and capital letters are ignored.

Given a string `s`, keep only its letters and digits, turn every letter into lowercase, and return `True` if the result reads the same from both ends. Otherwise return `False`. A string with nothing left after cleaning counts as a palindrome.

### Examples

**Example 1**
Input: `s = "Never odd, or even!"`
Output: `True`
Why: the cleaned text is `neveroddoreven`, which is symmetric.

**Example 2**
Input: `s = "Step on a cat"`
Output: `False`
Why: `steponacat` reversed is `tacanopets`.

**Example 3**
Input: `s = ".,!"`
Output: `True`
Why: nothing is left after cleaning, and an empty string is a palindrome.

### Constraints

- `s` has between 1 and 2·10⁵ characters.
- `s` contains printable ASCII characters only.
