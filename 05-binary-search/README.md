# Binary Search

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- The input is **sorted** (or sorted in pieces, like a rotated array) and the problem asks for
  O(log n).
- You need the **first / last position** where something becomes true: last timestamp ≤ t, first
  index where the array drops.
- The question is "what is the **smallest (or largest) value** that still works?", and checking one
  candidate is easy: *binary search on the answer* (Koko Eating Bananas).
- Two sorted things must be combined without merging them (Median of Two Sorted Arrays).

## Core idea

Keep a range `[l, r]` that is guaranteed to contain the answer. Look at the middle, and use one
comparison to prove that one half cannot contain the answer; throw it away. Each step halves the
range, so a million elements need only about 20 steps. The thing being searched doesn't have to be
an array: it can be a range of speeds, or the number of elements to take from one list. All you need
is a yes/no test that is **monotonic**: once it says yes, it keeps saying yes (or the other way round).

## How it runs

"Find the first value where `ok(x)` is true" (the boundary-search shape behind most of these problems):

```mermaid
flowchart TD
    A["l = lowest candidate, r = highest candidate"] --> B{"l at most r?"}
    B -->|"no"| C["Return best answer saved so far"]
    B -->|"yes"| D["m = l + (r - l) // 2"]
    D --> E{"ok at m?"}
    E -->|"yes"| F["Save m as best, search left: r = m - 1"]
    E -->|"no"| G["Search right: l = m + 1"]
    F --> B
    G --> B
```

## Code template

```python
def first_true(lo, hi, ok):
    # Step 1: the answer lies in [lo, hi]; best starts as "not found"
    l, r = lo, hi
    best = None
    while l <= r:
        # Step 2: test the middle candidate
        m = l + (r - l) // 2
        if ok(m):
            # Step 3: m works; remember it and look for a smaller one
            best = m
            r = m - 1
        else:
            # Step 4: m fails, so everything at or below m fails too
            l = m + 1
    return best
```

For a plain "find this value" search, return as soon as `nums[m] == target` and use
`nums[m] < target` to choose the side ([Binary Search](binary-search/README.md)).

## Example walkthrough

[Koko Eating Bananas](koko-eating-bananas/README.md) is the template with
`ok(k) = sum(ceil(p / k) for p in piles) <= h`, searched over speeds `1 .. max(piles)`.
With `piles = [4, 9, 6]`, `h = 5`:

| l | r | k = m | Hours needed | ok? | Next |
|---|---|---|---|---|---|
| 1 | 9 | 5 | 1 + 2 + 2 = 5 | yes | best = 5, r = 4 |
| 1 | 4 | 2 | 2 + 5 + 3 = 10 | no | l = 3 |
| 3 | 4 | 3 | 2 + 3 + 2 = 7 | no | l = 4 |
| 4 | 4 | 4 | 1 + 3 + 2 = 6 | no | l = 5 → stop |

```
speed:  1   2   3   4   5   6   7   8   9
ok?     no  no  no  no  yes yes yes yes yes
                        ^ first yes: answer 5
```

## Common mistakes

- Mixing loop styles: `while l <= r` goes with `m ± 1` updates; `while l < r` goes with `r = m`
  (as in Find Minimum). Mixing them causes infinite loops or skipped elements.
- Forgetting that the search space might be **answers**, not indices.
- Off-by-one on the initial `r` (`len(nums) - 1` for indices, the max possible answer for answer-search).
- A test that is not monotonic: binary search silently gives wrong answers.

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Binary Search](binary-search/README.md) | Easy | Halve `[l, r]` by comparing the middle with the target |
| [Search a 2D Matrix](search-a-2d-matrix/README.md) | Medium | Treat the grid as one sorted list; `divmod(m, cols)` |
| [Koko Eating Bananas](koko-eating-bananas/README.md) | Medium | Binary search on the speed; check hours with ceiling division |
| [Find Minimum In Rotated Sorted Array](find-minimum-in-rotated-sorted-array/README.md) | Medium | Compare middle with the right end to find the drop |
| [Search In Rotated Sorted Array](search-in-rotated-sorted-array/README.md) | Medium | One half is always sorted; range-check that half |
| [Time Based Key Value Store](time-based-key-value-store/README.md) | Medium | Per-key list sorted by time; last timestamp ≤ t |
| [Median of Two Sorted Arrays](median-of-two-sorted-arrays/README.md) | Hard | Binary search how many left-half elements come from the shorter array |
