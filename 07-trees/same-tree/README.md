# Same Tree

**NeetCode 150** · Trees · Easy · LeetCode #100

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get the roots of two binary trees. Decide whether they are identical: the same shape, with the
same value in every matching position.

```python
def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool
```

**Example:** `p = [8, 3, 5]`, `q = [8, 3, None, 5]` → `False`. Both trees hold 8, 3 and 5, but in `p`
the 5 is the root's right child, while in `q` it hangs under the 3.

```
   p:    8          q:    8
        / \              /
       3   5            3
                       /
                      5
```

## Key idea

Two trees are equal exactly when their roots are equal **and** their left subtrees are equal **and**
their right subtrees are equal. That definition is already a recursive function; the only work is
getting the `None` cases right. Comparing traversal lists (e.g. two inorder lists) is a trap:
different shapes can give the same list unless you also record the gaps.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Both empty:** `p` and `q` both `None` → `True`.
2. **Mismatch:** exactly one is `None`, or `p.val != q.val` → `False`.
3. **Recurse on both sides:** return `isSameTree(p.left, q.left) and isSameTree(p.right, q.right)`.

The `and` short-circuits, so the right side is skipped once the left side has failed.

## Visual

The decision made for every pair of positions `(p, q)`:

```mermaid
flowchart TD
    A["Compare positions p and q"] --> B{"Both empty?"}
    B -->|"yes"| C["Return True"]
    B -->|"no"| D{"One empty, or values differ?"}
    D -->|"yes"| E["Return False"]
    D -->|"no"| F["Compare left pair"]
    F --> G{"Left pair same?"}
    G -->|"no"| E
    G -->|"yes"| H["Compare right pair and return that"]
```

Trace for `p = [8, 3, 5]`, `q = [8, 3, None, 5]`:

| Call | p node | q node | Result |
|---|---|---|---|
| 1 | 8 | 8 | values match → check left pair |
| 2 | 3 | 3 | values match → check left pair |
| 3 | None | 5 | one empty → `False` |
| — | — | — | call 2 returns `False`, call 1 returns `False` (right pair never checked) |

## Complexity

- **Time:** O(min(n, m)). We stop at the first difference, and never go past the smaller tree.
- **Space:** O(h) recursion stack for the shorter height.

Serialising both trees with `None` markers and comparing the strings also works, but is O(n + m)
time and space every time.

## Common mistakes

- Checking `p.val != q.val` before making sure neither is `None` (crashes on `None.val`).
- Returning `True` as soon as the roots match, without recursing.
- Comparing traversals without null markers, which can't tell `[7, None, 3]` from `[7, 3]` (their preorders are both 7, 3).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [same-tree](https://leetcode.com/problems/same-tree/)
