# Time Based Key Value Store

**NeetCode 150** · Binary Search · Medium · LeetCode #981

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Design a key-value store that remembers history. `set(key, value, timestamp)` records that `key`
had `value` at that moment. `get(key, timestamp)` returns the value the key had at that moment:
the value from the latest `set` whose timestamp is not after the requested one, or `""` if there is
none. For any key, the timestamps passed to `set` keep increasing.

```python
class TimeMap:
    def __init__(self): ...
    def set(self, key: str, value: str, timestamp: int) -> None: ...
    def get(self, key: str, timestamp: int) -> str: ...
```

**Example:** `set("mood", "sleepy", 2)`, `set("mood", "happy", 5)`, `set("mood", "busy", 9)`.
Then `get("mood", 7)` → `"happy"` (the latest change at or before time 7 was at time 5), and
`get("mood", 1)` → `""`.

## Key idea

Store a list of `(timestamp, value)` per key. Because timestamps only increase, **appending keeps
each list sorted for free**. A `get` then asks "what is the last entry with time ≤ t?", which is a
binary search for a boundary. Scanning the list backwards from the end is O(n) per `get`.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Per-key history:** a dict `store` from key to a list of `(timestamp, value)`.
2. **set appends:** `store.setdefault(key, []).append((timestamp, value))`.
3. **get binary searches:** if `entries[m]` has time ≤ `timestamp`, it is a candidate: save its
   value in `res` and look right (`l = m + 1`) for a later one; otherwise look left (`r = m - 1`).
4. **No match:** if nothing qualified, `res` is still `""`.

## Visual

```mermaid
flowchart TD
    A["get key, t: entries = list for key"] --> B["l = 0, r = last index, res = empty string"]
    B --> C{"l at most r?"}
    C -->|"no"| D["Return res"]
    C -->|"yes"| E["m = middle"]
    E --> F{"time at m at most t?"}
    F -->|"yes"| G["res = value at m, l = m + 1"]
    F -->|"no"| H["r = m - 1"]
    G --> C
    H --> C
```

Trace for `get("mood", 7)` with entries `[(2, sleepy), (5, happy), (9, busy)]`:

| Step | l | r | m | entries[m] | time ≤ 7? | res after | Update |
|---|---|---|---|---|---|---|---|
| 1 | 0 | 2 | 1 | (5, happy) | yes | `"happy"` | `l = 2` |
| 2 | 2 | 2 | 2 | (9, busy) | no | `"happy"` | `r = 1` |
| end | 2 | 1 | | | | | return `"happy"` |

The store and the timeline for `"mood"`:

```
store = { "mood": [ (2,"sleepy"), (5,"happy"), (9,"busy") ] }

time:   1   2   3   4   5   6   7   8   9   10
            |sleepy     |happy      |busy
                                ^ get at 7 -> last change at or before 7 is "happy"
```

## Complexity

- **Time:** `set` is O(1); `get` is O(log n) where n is the number of sets for that key.
- **Space:** O(total number of sets).

The brute force `get` scans the key's whole history: O(n) per call.

## Common mistakes

- Returning only on an exact timestamp match: the request usually falls *between* stored times.
- Sorting the list on every `set`: unnecessary, since timestamps already arrive in order.
- Forgetting the unknown-key case: `self.store[key]` raises `KeyError`; use `.get(key, [])`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [time-based-key-value-store](https://leetcode.com/problems/time-based-key-value-store/)
