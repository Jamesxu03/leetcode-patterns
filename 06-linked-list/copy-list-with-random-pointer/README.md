# Copy List With Random Pointer

**NeetCode 150** · Linked List · Medium · LeetCode #138

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Each node of this linked list has a value, a `next` pointer, and an extra `random` pointer that can
point to any node in the list or to `None`. Build a completely separate copy: brand-new nodes with
the same values, whose `next` and `random` pointers mirror the original's structure but point only
at the new nodes. Return the head of the copy.

```python
def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]'
```

**Example:** three nodes `4 → 9 → 6` where `4.random = 6`, `9.random = 4`, `6.random = None`.
The copy is three new nodes `4' → 9' → 6'` with `4'.random = 6'`, `9'.random = 4'`, `6'.random = None`.

## Key idea

The difficulty is that a `random` pointer may point to a node **whose copy doesn't exist yet**.
Fix that by separating creation from wiring: first create every copy and record
`original → copy` in a hash map, then do a second pass where every pointer is just a map lookup.
Putting `None → None` in the map means `None` pointers need no special case. Without the map you'd
search the copy for the right node every time, which is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Create the copies:** walk the list; for each node `cur`, store `old_to_new[cur] = Node(cur.val)`.
   Start the map with `{None: None}`.
2. **Wire the pointers:** walk again; `copy.next = old_to_new[cur.next]` and
   `copy.random = old_to_new[cur.random]`.
3. **Return the new head:** `old_to_new[head]` (which is `None` for an empty list).

## Visual

```mermaid
flowchart TD
    A["Map starts with None to None"] --> B["Pass 1: walk the original list"]
    B --> C["For each node: map node to a new node with the same value"]
    C --> D["Pass 2: take the next original node cur"]
    D --> E["copy.next = map at cur.next"]
    E --> F["copy.random = map at cur.random"]
    F --> G{"More nodes?"}
    G -->|"yes"| D
    G -->|"no"| H["Return map at head"]
```

Trace for `4 → 9 → 6` (randoms: 4 → 6, 9 → 4, 6 → None). Primes are copies:

| Pass | cur | Map after / pointers set |
|---|---|---|
| 1 | 4 | `{None: None, 4: 4'}` |
| 1 | 9 | `{..., 9: 9'}` |
| 1 | 6 | `{..., 6: 6'}` |
| 2 | 4 | `4'.next = 9'`, `4'.random = 6'` |
| 2 | 9 | `9'.next = 6'`, `9'.random = 4'` |
| 2 | 6 | `6'.next = None`, `6'.random = None` |

The original (top) and the copy (bottom). `next` arrows go right; `random` arrows are listed below:

```
original:   [4] ---> [9] ---> [6] ---> None
             |        |        |
            map      map      map           old_to_new links each original to its copy
             v        v        v
copy:       [4'] --> [9'] --> [6'] --> None

random:     4 -> 6     9 -> 4     6 -> None
copy:       4'-> 6'    9'-> 4'    6'-> None     (looked up in the map, never the originals)
```

## Complexity

- **Time:** O(n). Two passes, each with O(1) map lookups.
- **Space:** O(n) for the map (the copy itself is the required output).

Without a map, finding each copy's random target means walking the list: O(n²). (An O(1)-extra-space
version interleaves copies between original nodes, but it is harder to get right.)

## Common mistakes

- Setting `random` in the first pass, before the target's copy exists.
- Pointing a copy's `random` at an **original** node (a shallow copy), which the checker rejects.
- Forgetting `None` in the map, so `old_to_new[cur.random]` raises `KeyError` for nodes with no random.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [copy-list-with-random-pointer](https://leetcode.com/problems/copy-list-with-random-pointer/)
