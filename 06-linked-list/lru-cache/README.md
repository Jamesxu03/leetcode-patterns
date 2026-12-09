# LRU Cache

**NeetCode 150** · Linked List · Medium · LeetCode #146

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a fixed-size key-value cache. `get(key)` returns the stored value, or `-1` if the key isn't
there. `put(key, value)` inserts or updates a key. Both a successful `get` and any `put` count as
"using" that key. When a `put` would push the cache over its capacity, throw out the key that has
gone the longest without being used. Both operations must be O(1) on average.

```python
class LRUCache:
    def __init__(self, capacity: int): ...
    def get(self, key: int) -> int: ...
    def put(self, key: int, value: int) -> None: ...
```

**Example:** capacity 2: `put(1, 10)`, `put(2, 20)`, `get(1)` → `10`, then `put(3, 30)` evicts key 2
(key 1 was used more recently), so `get(2)` → `-1`.

## Key idea

We need two things in O(1): find a key (a **hash map**) and keep keys in order of last use, with
cheap "move to the most-recent end" and "drop the least-recent end" (a **doubly linked list**:
with `prev` and `next` pointers a node can unlink itself in O(1)). The map stores `key → node`, so
we jump straight to a node and move it. Two dummy nodes at the ends remove all edge cases. Keeping
keys in a plain list makes "move to the end" O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Map plus list:** `cache = {}`; dummies `left` (least recently used side) and `right` (most
   recently used side), linked to each other.
2. **Two helpers:** `_remove(node)` unlinks a node; `_insert(node)` puts it just before `right`.
3. **get:** if present, `_remove` then `_insert` the node (it's now most recent) and return its
   value; else `-1`.
4. **put:** if the key exists, `_remove` its old node. Create a new node, store it in the map,
   `_insert` it.
5. **Evict:** if `len(cache) > capacity`, the node right after `left` is the least recently used:
   `_remove` it and delete its key from the map.

## Visual

```mermaid
flowchart TD
    A["put key, value"] --> B{"Key already in cache?"}
    B -->|"yes"| C["Unlink the old node"]
    B -->|"no"| D["Create node, map key to it"]
    C --> D
    D --> E["Insert node next to right dummy: most recent"]
    E --> F{"Size bigger than capacity?"}
    F -->|"yes"| G["Unlink node after left dummy, delete its key"]
    F -->|"no"| H["Done"]
    G --> H
```

Trace with capacity 2 (list shown from least to most recently used):

| Step | Operation | Returns | List (LRU → MRU) | Map keys |
|---|---|---|---|---|
| 1 | put(1, 10) | | `1` | {1} |
| 2 | put(2, 20) | | `1, 2` | {1, 2} |
| 3 | get(1) | 10 | `2, 1` | {1, 2} |
| 4 | put(3, 30) | | `2, 1, 3` → evict 2 → `1, 3` | {1, 3} |
| 5 | get(2) | -1 | `1, 3` | {1, 3} |
| 6 | get(3) | 30 | `1, 3` | {1, 3} |

The structure after step 4 (`L` and `R` are the dummy nodes):

```
 map:  { 1: --.   3: --. }
              |        |
              v        v
   L <=> [1: 10] <=> [3: 30] <=> R
   ^                             ^
 least recently used         most recently used
 (evicted first)             (inserted here)

 evicting 2 at step 4:   L <=> [2: 20] <=> [1: 10] ...
                         L.next = [1: 10]  and  [1: 10].prev = L   ->  [2: 20] is unlinked
```

## Complexity

- **Time:** O(1) for `get` and `put`: a map lookup plus a constant number of pointer changes.
- **Space:** O(capacity) for the map and the list nodes.

A brute force keeping keys in a Python list (and calling `list.remove` to refresh one) is O(n) per
operation. (Python's `OrderedDict` with `move_to_end` gives the same O(1) behaviour built in.)

## Common mistakes

- Forgetting to store the **key** in the node: on eviction you have the node, and need its key to
  delete it from the map.
- Not refreshing recency on `get`, or on a `put` that updates an existing key.
- Evicting before inserting with the wrong check (`>=` vs `>`), which throws out a key too early.
- Updating an existing key without unlinking its old node, so the list holds a stale duplicate.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [lru-cache](https://leetcode.com/problems/lru-cache/)
