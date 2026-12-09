# Arrays & Hashing

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The question is "have I seen this before?", "how many times does each value appear?" or
  "which items belong together?".
- A brute force compares every pair (O(n²)) and you need O(n).
- Order inside the input doesn't matter, only values, counts or membership.
- You need to group things by some property (same letters, same row/box, same run).

## Core idea
A hash set or hash map (Python `set` / `dict`) answers "is x here?" and "what's stored for x?"
in O(1) on average. So instead of searching the input again for every element, make **one pass**
and store what you've learned so far: values seen, counts, or a key → list of items. The art is
choosing the **key**: the value itself (Contains Duplicate), the value you still need (Two Sum),
a letter-count signature (Group Anagrams), or a coordinate like the box number (Valid Sudoku).
Some problems in this group are pure array tricks instead (prefix/suffix products, length-prefixed
encoding), but they share the same goal: one or two linear passes.

## How it runs

```mermaid
flowchart TD
    A["Create an empty set or map"] --> B["Take the next item x"]
    B --> C["Compute the key for x"]
    C --> D{"Is the key already stored?"}
    D -->|"yes"| E["Use it: answer found, count up, or add x to its group"]
    D -->|"no"| F["Store the key with x or a count"]
    E --> G{"More items?"}
    F --> G
    G -->|"yes"| B
    G -->|"no"| H["Return the answer built from the map"]
```

## Code template
```python
from collections import defaultdict
from typing import List


def one_pass_with_map(items: List[int]):
    # Step 1: the memory: a set, a counter, or key -> list of items
    seen = defaultdict(list)
    for x in items:
        # Step 2: turn the item into a key (the value, target - x, a signature, ...)
        key = x
        # Step 3: check what we already stored under that key
        if key in seen:
            pass  # found a repeat / partner / group member: act on it
        # Step 4: store this item so later items can find it
        seen[key].append(x)
    # Step 5: build the answer from the map
    return list(seen.values())
```

## Example walkthrough
[Group Anagrams](group-anagrams/README.md) is the clearest "choose the right key" problem.
For `["pots", "stop", "cat", "tops", "act", "dog"]`:

1. `"pots"` → letter counts `o1 p1 s1 t1` → new key, group `[pots]`.
2. `"stop"` → same counts → appended: `[pots, stop]`.
3. `"cat"` → `a1 c1 t1` → new group `[cat]`.
4. `"tops"` → joins the first group; `"act"` joins `[cat]`; `"dog"` starts its own group.

Result: `[[pots, stop, tops], [cat, act], [dog]]`, one pass, O(1) work per letter. The README for
that problem has the full diagram and trace table.

## Common mistakes
- Using a `list` for membership checks (`x in list` is O(n)), which silently makes the solution O(n²).
- Using an unhashable key: lists can't be dict keys, convert to a `tuple`.
- Storing an item **before** checking for it, so it matches itself (Two Sum).
- Forgetting edge cases: empty input, all duplicates, negative numbers.

## Watch it
- VisuAlgo, hash table: [visualgo.net/en/hashtable](https://visualgo.net/en/hashtable)

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Contains Duplicate](contains-duplicate/README.md) | Easy | Set of seen values; stop at the first repeat |
| [Valid Anagram](valid-anagram/README.md) | Easy | One counter: +1 for s, −1 for t, all must end at 0 |
| [Two Sum](two-sum/README.md) | Easy | Map value → index; look up `target - x` before storing x |
| [Group Anagrams](group-anagrams/README.md) | Medium | 26-letter count tuple as the dictionary key |
| [Top K Frequent Elements](top-k-frequent-elements/README.md) | Medium | Bucket sort by frequency (counts are at most n) |
| [Encode and Decode Strings](encode-and-decode-strings/README.md) | Medium | Length prefix `len#string`, so content can't confuse the decoder |
| [Product of Array Except Self](product-of-array-except-self/README.md) | Medium | Prefix products left to right, then suffix products right to left |
| [Valid Sudoku](valid-sudoku/README.md) | Medium | Sets per row, column and box; box key is `(r // 3, c // 3)` |
| [Longest Consecutive Sequence](longest-consecutive-sequence/README.md) | Medium | Set; only count up from numbers where `x - 1` is missing |
