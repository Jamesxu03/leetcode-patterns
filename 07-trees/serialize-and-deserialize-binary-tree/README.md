# Serialize And Deserialize Binary Tree

**NeetCode 150** · Trees · Hard · LeetCode #297

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Design a `Codec` class with two methods: `serialize` turns any binary tree into a string, and
`deserialize` turns that string back into a tree with exactly the same shape and values. The string
format is up to me; the only requirement is that the round trip gives back the original tree.

```python
class Codec:
    def serialize(self, root: Optional[TreeNode]) -> str
    def deserialize(self, data: str) -> Optional[TreeNode]
```

**Example:** the tree `[7, -3, 2, None, None, 11]` serialises to `"7,-3,N,N,2,11,N,N,N"`, and
deserialising that string rebuilds the same tree.

```
        7
       / \
     -3   2
         /
        11
```

## Key idea

A plain preorder list like `7, -3, 2, 11` is ambiguous: many shapes produce it. Adding an `N`
marker for every empty child removes the ambiguity, because the reader always knows when a branch
stops. Then deserialising is just "do the same preorder walk again, but read tokens instead of
writing them". Commas between tokens handle negative and multi-digit values.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Preorder with markers:** visit node, left, right; write the value, or `N` for an empty spot.
2. **Join:** `",".join(tokens)`.
3. **Split and read in order:** `tokens = data.split(",")` and a shared position `pos`.
4. **Rebuild:** read a token; `N` → return `None`; otherwise create the node, then build its
   left subtree, then its right subtree, from the following tokens.

## Visual

The example tree, including the empty spots, labelled with the token index each one writes
(and later reads):

```mermaid
flowchart TD
    A["7, token 0"] --> B["-3, token 1"]
    A --> C["2, token 4"]
    B --> D["N, token 2"]
    B --> E["N, token 3"]
    C --> F["11, token 5"]
    C --> G["N, token 8"]
    F --> H["N, token 6"]
    F --> I["N, token 7"]
```

Deserialise trace for `"7,-3,N,N,2,11,N,N,N"`:

| pos | token | Action | Call stack (open nodes waiting for a child) |
|---|---|---|---|
| 0 | 7 | create 7, read its left | 7 |
| 1 | -3 | create -3 as 7.left, read its left | 7, -3 |
| 2 | N | -3.left = None, read -3.right | 7, -3 |
| 3 | N | -3.right = None, -3 done, read 7.right | 7 |
| 4 | 2 | create 2 as 7.right, read its left | 7, 2 |
| 5 | 11 | create 11 as 2.left, read its left | 7, 2, 11 |
| 6 | N | 11.left = None | 7, 2, 11 |
| 7 | N | 11.right = None, 11 done | 7, 2 |
| 8 | N | 2.right = None, 2 done, 7 done | — |

## Complexity

- **Time:** O(n) for each direction; every node and every empty spot is one token.
- **Space:** O(n) for the string and token list, plus O(h) recursion.

A level-order (BFS) format with `N` markers works equally well. Storing preorder + inorder without
markers also works only if values are unique, and needs the O(n) rebuild from Construct Binary Tree.

## Common mistakes

- Leaving out the `None` markers, so different trees serialise to the same string.
- Writing values without a separator: `1,12` vs `11,2` become the same `112`.
- Using a fresh position counter in each recursive call instead of one shared position.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [serialize-and-deserialize-binary-tree](https://leetcode.com/problems/serialize-and-deserialize-binary-tree/)
