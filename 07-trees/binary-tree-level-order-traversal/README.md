# Binary Tree Level Order Traversal

**NeetCode 150** · Trees · Medium · LeetCode #102

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Read a binary tree row by row, top to bottom, and left to right inside each row. Return one list
per row, holding the values of that row.

```python
def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]
```

**Example:** `[8, 4, 11, None, 6, 9, 14]` → `[[8], [4, 11], [6, 9, 14]]`.

```
          8           row 0: 8
        /   \
       4     11       row 1: 4, 11
        \   /  \
         6 9    14    row 2: 6, 9, 14
```

## Key idea

A queue naturally visits nodes in order of distance from the root (BFS). The only extra trick is
knowing where one level ends: at the start of each round the queue contains **exactly** the next
level, so freeze `len(queue)` and pop that many nodes. A DFS that passes the depth down also works,
but BFS matches the shape of the answer directly.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start the queue:** return `[]` for an empty tree, otherwise `queue = deque([root])`.
2. **Freeze the level size:** loop `for _ in range(len(queue))`; nodes added during this loop belong
   to the next level and are not popped yet.
3. **Record and enqueue children:** append `node.val` to `level`, push `node.left` and `node.right` if present.
4. **Close the level:** append `level` to `result`; repeat until the queue is empty.

## Visual

The example tree with the BFS pop order in each label:

```mermaid
flowchart TD
    A["8, pop 1, level 0"] --> B["4, pop 2, level 1"]
    A --> C["11, pop 3, level 1"]
    B -->|"right"| D["6, pop 4, level 2"]
    C --> E["9, pop 5, level 2"]
    C --> F["14, pop 6, level 2"]
```

Trace:

| Round | Queue at start | Size | Popped | Pushed | `level` | `result` after |
|---|---|---|---|---|---|---|
| 1 | [8] | 1 | 8 | 4, 11 | [8] | [[8]] |
| 2 | [4, 11] | 2 | 4, 11 | 6, then 9, 14 | [4, 11] | [[8], [4, 11]] |
| 3 | [6, 9, 14] | 3 | 6, 9, 14 | — | [6, 9, 14] | [[8], [4, 11], [6, 9, 14]] |

## Complexity

- **Time:** O(n). Each node is pushed and popped once.
- **Space:** O(w) for the queue, where w is the widest level (about n/2 for a full tree), plus the output.

A naive approach that re-walks the tree once per depth (collect all nodes at depth d) is O(n · h).

## Common mistakes

- Using `while queue` without fixing the size, so one "level" swallows its children too.
- Calling `len(queue)` inside the loop condition after pushing (Python's `range(len(queue))` is
  evaluated once, which is what we want; a `while` counter checked against `len(queue)` is not).
- Using a list with `pop(0)`, which is O(n) per pop; use `collections.deque`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [binary-tree-level-order-traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
