A word game turns one word into another by changing **one letter at a time**, and every word along the way must be in the dictionary `wordList`.

Given `beginWord`, `endWord` and `wordList`, return the number of words in the shortest such chain (counting both ends), or `0` if there is none. `beginWord` itself need not be in the list.

### Examples

**Example 1**
Input: `beginWord = "cold"`, `endWord = "warm"`, `wordList = ["cord","card","ward","warm","worm","word","wore"]`
Output: `5`
Why: cold → cord → card → ward → warm.

**Example 2**
Input: `beginWord = "pin"`, `endWord = "pan"`, `wordList = ["pun","pen"]`
Output: `0`
Why: "pan" is not in the list.

**Example 3**
Input: `beginWord = "aa"`, `endWord = "bb"`, `wordList = ["ab","bb"]`
Output: `3`

### Constraints

- All words have the same length (1 to 10 letters); up to 5000 words.
