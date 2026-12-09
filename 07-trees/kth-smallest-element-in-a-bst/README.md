# Kth Smallest Element In a Bst

**NeetCode 150** · Trees · Medium · LeetCode #230

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Given a binary search tree and a number `k` (counting from 1), return the k-th smallest value
stored in the tree. `k` is always between 1 and the number of nodes.

```python
def kthSmallest(self, root: Optional[TreeNode], k: int) -> int
```

**Example:** for the BST below and `k = 3` the answer is `6` (sorted values: 2, 4, **6**, 9, 13, 15).

```
          9
        /   \
       4     13
      / \      \
     2   6      15
```

## Key idea

Inorder traversal (left subtree, node, right subtree) of a BST produces the values **in sorted
order**. So the k-th node visited in inorder is the answer. Doing it iteratively with a stack lets
us stop the moment we reach it, instead of building the full sorted list (O(n)) and indexing.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Stack and counter:** `stack = []`, `cur = root`, `count = 0`.
2. **Dive left:** while `cur` exists, push it and move to `cur.left`.
3. **Pop the next smallest:** pop from the stack, `count += 1`; if `count == k`, return its value.
4. **Go right:** set `cur = cur.right`; its subtree holds the next values in order.

## Visual

The BST with the inorder pop order in each label (we stop at pop 3 when `k = 3`):

```mermaid
flowchart TD
    A["9, pop 4"] --> B["4, pop 2"]
    A --> C["13, pop 5"]
    B --> D["2, pop 1"]
    B --> E["6, pop 3: count = k, answer"]
    C -->|"right"| F["15, pop 6"]
```

Trace for `k = 3`:

| Action | `cur` after | Stack (bottom → top) | count |
|---|---|---|---|
| dive: push 9, 4, 2 | None | [9, 4, 2] | 0 |
| pop 2, go right | None | [9, 4] | 1 |
| pop 4, go right | 6 | [9] | 2 |
| dive: push 6 | None | [9, 6] | 2 |
| pop 6 | — | [9] | **3 = k → return 6** |

## Complexity

- **Time:** O(h + k). We dive down at most h levels, then pop k nodes.
- **Space:** O(h) for the stack.

The simple version (full inorder into a list, return `list[k-1]`) is O(n) time and O(n) space.

## Common mistakes

- Off-by-one: `k` counts from 1, so check `count == k` right after incrementing.
- Using preorder or level order, which don't come out sorted.
- Forgetting `cur = cur.right` after a pop, which loops forever or skips right subtrees.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [kth-smallest-element-in-a-bst](https://leetcode.com/problems/kth-smallest-element-in-a-bst/)
