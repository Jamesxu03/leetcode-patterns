# Two Pointers

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The input is **sorted** (or you're allowed to sort it) and you're looking for a pair or triple
  with some sum.
- You compare things from **both ends** of an array or string (palindromes, reversing).
- Each step can safely **throw away** one end: "this element can't be part of any better answer".
- You need O(1) extra space where a hash map would otherwise do the job.

## Core idea
Put one index at the start and one at the end, and move them toward each other. At each step you
look at the two elements and decide which one is no longer useful, then move that pointer inward.
Because every step discards one candidate, the whole scan is O(n) instead of checking all O(n²)
pairs. The hard part is the **argument** for which pointer to move: in Two Sum II a sum that's too
big means the right value is too big; in Container With Most Water the shorter wall is the limit;
in Trapping Rain Water the side with the smaller max is the bottleneck.

## How it runs

```mermaid
flowchart TD
    A["l = 0, r = last index"] --> B{"l less than r?"}
    B -->|"no"| F["Return the best answer"]
    B -->|"yes"| C["Look at the elements at l and r"]
    C --> D{"Which end can be discarded?"}
    D -->|"left end"| E["l = l + 1"]
    D -->|"right end"| G["r = r - 1"]
    D -->|"found it"| H["Record or return the answer"]
    E --> B
    G --> B
    H --> B
```

## Code template
```python
from typing import List


def two_pointers(nums: List[int], target: int) -> List[int]:
    # Step 1: one pointer at each end (sort first if order doesn't matter)
    l, r = 0, len(nums) - 1
    while l < r:
        current = nums[l] + nums[r]
        # Step 2: decide which end is useless and move that pointer inward
        if current > target:
            r -= 1
        elif current < target:
            l += 1
        # Step 3: a match: return it (or record it and move both pointers)
        else:
            return [l, r]
    return []
```

## Example walkthrough
[Two Sum II](two-sum-ii-input-array-is-sorted/README.md) with `numbers = [1, 4, 6, 9, 12]`,
`target = 15`:

1. `1 + 12 = 13` is too small → `1` can't pair with anything (12 is the biggest), so `l` moves right.
2. `4 + 12 = 16` is too big → `12` can't pair with anything left, so `r` moves left.
3. `4 + 9 = 13` is too small → `l` moves right.
4. `6 + 9 = 15` → found, positions `[3, 4]` (1-indexed).

Four steps instead of checking all ten pairs. The problem's README has the diagram and trace.
[3Sum](3sum/README.md) is this same loop run once for every possible first number.

## Common mistakes
- Using `l <= r` so an element pairs with itself.
- Moving the wrong pointer; always say out loud *why* the element you drop can't be in the answer.
- Forgetting to skip duplicate values when the answer must list each combination once (3Sum).
- Applying this to an unsorted array where the "which end to drop" argument doesn't hold.

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Valid Palindrome](valid-palindrome/README.md) | Easy | Compare from both ends, skipping non-alphanumeric characters |
| [Two Sum II Input Array Is Sorted](two-sum-ii-input-array-is-sorted/README.md) | Medium | Sum too big → move r left; too small → move l right |
| [3Sum](3sum/README.md) | Medium | Sort, fix the first number, Two Sum II on the rest, skip duplicates |
| [Container With Most Water](container-with-most-water/README.md) | Medium | Always move the shorter wall inward |
| [Trapping Rain Water](trapping-rain-water/README.md) | Hard | Settle the side whose running max is smaller |
