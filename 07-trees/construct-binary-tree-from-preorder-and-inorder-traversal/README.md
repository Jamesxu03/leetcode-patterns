# Construct Binary Tree From Preorder And Inorder Traversal

**NeetCode 150** · Trees · Medium · LeetCode #105

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Someone walked a binary tree twice and wrote down the values: once in **preorder** (node, left,
right) and once in **inorder** (left, node, right). All values are distinct. Rebuild the original
tree from the two lists and return its root.

```python
def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]
```

**Example:** `preorder = [5, 2, 1, 3, 8, 9]`, `inorder = [1, 2, 3, 5, 8, 9]` → the tree
`[5, 2, 8, 1, 3, None, 9]`:

```
          5
        /   \
       2     8
      / \     \
     1   3     9
```

## Key idea

Preorder always starts with the root. Find that root in inorder: everything to its left is the left
subtree, everything to its right is the right subtree. Then the same thing happens recursively.
Two details make it O(n): a **hash map** from value to inorder index (instead of `inorder.index()`,
which is O(n) per call), and a **shared pointer** into preorder (instead of slicing lists), because
building left-before-right consumes preorder in exactly the order it was written.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Index map:** `index[val] = position in inorder`; `next_pre = 0`.
2. **Take the next root:** in `build(lo, hi)` (an inorder range), stop if `lo > hi`; otherwise
   `val = preorder[next_pre]`, advance the pointer, create the node.
3. **Split inorder:** `mid = index[val]`; the left subtree is `lo..mid-1`, the right is `mid+1..hi`.
4. **Build left, then right:** order matters, since preorder lists the whole left subtree before the right.

## Visual

The recursion tree of `build(lo, hi)` calls (inorder index ranges), numbered in the order they
take a value from preorder:

```mermaid
flowchart TD
    A["call 1, range 0-5: take 5, mid 3"] -->|"left 0-2"| B["call 2, range 0-2: take 2, mid 1"]
    A -->|"right 4-5"| C["call 5, range 4-5: take 8, mid 4"]
    B -->|"left 0-0"| D["call 3, range 0-0: take 1"]
    B -->|"right 2-2"| E["call 4, range 2-2: take 3"]
    C -->|"left 4-3"| F["empty range: None"]
    C -->|"right 5-5"| G["call 6, range 5-5: take 9"]
```

Trace:

| Call | inorder range | `next_pre` before | root value | mid | left range | right range |
|---|---|---|---|---|---|---|
| 1 | 0–5 | 0 | 5 | 3 | 0–2 | 4–5 |
| 2 | 0–2 | 1 | 2 | 1 | 0–0 | 2–2 |
| 3 | 0–0 | 2 | 1 | 0 | empty | empty |
| 4 | 2–2 | 3 | 3 | 2 | empty | empty |
| 5 | 4–5 | 4 | 8 | 4 | empty | 5–5 |
| 6 | 5–5 | 5 | 9 | 5 | empty | empty |

```
preorder: [5 | 2 1 3 | 8 9]      root | left subtree | right subtree
inorder:  [1 2 3 | 5 | 8 9]      left subtree | root | right subtree
```

## Complexity

- **Time:** O(n). Each value becomes a node once, and each split is an O(1) map lookup.
- **Space:** O(n) for the map, plus O(h) recursion stack.

The textbook version that slices lists and calls `inorder.index(root)` each time is O(n²) in the
worst case (a chain).

## Common mistakes

- Building the right subtree before the left while using a shared preorder pointer.
- Off-by-one in the slice sizes when using the slicing version (left size is `mid`, not `mid + 1`).
- Using `list.index` inside the recursion, which quietly makes it O(n²).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [construct-binary-tree-from-preorder-and-inorder-traversal](https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/)
