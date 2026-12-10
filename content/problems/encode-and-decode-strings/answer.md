## Intuition

The decoder must know where one string stops and the next one starts. Any separator character can also appear *inside* a string, so we either have to **escape** it or tell the decoder the **length** up front.

## Brute force idea

Turn every character into its number code (`ord`), join codes with commas and strings with `;`. Numbers and those two symbols can never be confused with content. It works but blows the text up several times and does a conversion per character.

## Better idea

Keep the text but **escape** the separator: write every `/` as `//`, and end each string with `/:`. The decoder reads character by character: `//` means a literal slash, `/:` means "end of string". O(n) time and space.

## Optimal idea

Write each string as `<length>#<content>`. The decoder reads digits up to the `#`, then copies exactly that many characters, whatever they are. No escaping and no scanning of the content: O(n) time, and only a few extra characters per string.

## Dry run

Optimal solution on `["map", "a#b", ""]` → encoded `3#map3#a#b0#`:

| i | read length | piece | next i |
|---|---|---|---|
| 0 | 3 | `map` | 5 |
| 5 | 3 | `a#b` | 10 |
| 10 | 0 | `` | 12 (end) |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n) with a large constant (one conversion per character) | O(n), several output characters per input character |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Using a plain separator like `,` that can appear inside a string.
- Forgetting empty strings: `""` must still produce its own entry.
- Reading a single digit for the length: lengths can be 10 or more.

## Similar problems

- String Compression
- Count and Say
- Serialize and Deserialize Binary Tree
