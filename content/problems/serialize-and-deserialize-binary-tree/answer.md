## Intuition

A traversal alone is ambiguous, but a traversal that also writes a marker for every **missing child** describes the shape exactly, so it can be read back in the same order.

## Brute force idea

Write the tree as a nested string `(value,left,right)` and parse it back by searching for matching brackets and slicing substrings. Simple to write, but slicing makes it O(n²).

## Better idea

Pre-order traversal into tokens with `#` for empty children, joined by commas. Deserialise recursively with an index into the token list. O(n) time, O(h) recursion.

## Optimal idea

Level-order (BFS) encoding with `#` markers; deserialise with a queue that attaches the next two tokens as the children of each node. O(n) time and no recursion.

## Dry run

Better solution on `[5, 2, 9, None, None, 7, 11]`:

| step | text |
|---|---|
| serialise | `5,2,#,#,9,7,#,#,11,#,#` |
| read 5 | root, then read its left subtree |
| read 2, #, # | leaf 2 |
| read 9, 7, #, #, 11, #, # | right subtree |

## Complexity

| Level | Time | Space |
|---|---|---|
| Brute | O(n^2) | O(n^2) for the slices |
| Better | O(n) | O(n) |
| Optimal | O(n) | O(n) |

## Common pitfalls

- Leaving out null markers, so different shapes give the same text.
- Separating multi-digit and negative numbers ambiguously.
- Using recursion on very deep trees in languages with small stacks.

## Similar problems

- Encode and Decode Strings
- Serialize and Deserialize BST
- Construct Binary Tree from Preorder and Inorder Traversal
