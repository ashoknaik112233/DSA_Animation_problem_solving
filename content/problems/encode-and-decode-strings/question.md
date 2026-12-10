A messaging service can only send **one string** over the wire, but users want to send a whole list of strings in one go.

Design an `encode` function that packs a list of strings into a single string, and a `decode` function that unpacks it back into the **exact same list**. The strings may contain any characters, including the ones you might like to use as separators, and may be empty.

`solve(strs)` encodes `strs`, decodes the result, and returns the decoded list.

### Examples

**Example 1**
Input: `strs = ["map", "a#b", ""]`
Output: `["map", "a#b", ""]`
Why: the `#` inside the second string and the empty third string must both survive the round trip.

**Example 2**
Input: `strs = ["12#ab", "x"]`
Output: `["12#ab", "x"]`
Why: a string that itself looks like a length header must not confuse the decoder.

**Example 3**
Input: `strs = []`
Output: `[]`

### Constraints

- Up to 200 strings, each up to 200 characters long.
- Any of the 256 basic characters may appear.
