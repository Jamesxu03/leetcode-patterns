# Longest Consecutive Sequence

**NeetCode 150** · Arrays & Hashing · Medium · LeetCode #128

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get an unsorted list of integers. Find the length of the longest run of whole numbers that
go up by exactly 1 each time (like 7, 8, 9, 10), where each number in the run appears somewhere in
the list. Position in the list doesn't matter. The solution must be O(n).

```python
def longestConsecutive(self, nums: List[int]) -> int
```

**Example:** `nums = [9, 2, 30, 4, 3, 5]` → `4`, because 2, 3, 4, 5 are all present.

## Key idea

Sorting makes runs obvious but costs O(n log n). Instead, put the numbers in a **set** and only
start counting from numbers that are the **start of a run** (`x - 1` is missing). From a start,
walk `x + 1, x + 2, ...` while present. Each number belongs to exactly one run and is walked over
once, so the total work is O(n) even though there's a `while` inside the `for`.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Build a set:** `num_set = set(nums)`.
2. **Only start at a run's beginning:** skip `x` if `x - 1` is in the set.
3. **Extend the run:** `length = 1`; while `x + length` is in the set, `length += 1`.
4. **Keep the best:** `longest = max(longest, length)`.

## Visual

```mermaid
flowchart TD
    A["num_set = set of nums, longest = 0"] --> B["Take next x in num_set"]
    B --> C{"Is x - 1 in num_set?"}
    C -->|"yes, not a start"| B
    C -->|"no, x starts a run"| D["length = 1"]
    D --> E{"Is x + length in num_set?"}
    E -->|"yes"| F["length = length + 1"]
    F --> E
    E -->|"no"| G["longest = max of longest and length"]
    G --> B
```

Trace for `nums = [9, 2, 30, 4, 3, 5]` (set iteration order may differ; the result doesn't):

| x | x − 1 in set? | Start? | Run walked | length | longest |
|---|---|---|---|---|---|
| 9 | 8: no | yes | 9 | 1 | 1 |
| 2 | 1: no | yes | 2, 3, 4, 5 | 4 | **4** |
| 30 | 29: no | yes | 30 | 1 | 4 |
| 4 | 3: yes | no | | | 4 |
| 3 | 2: yes | no | | | 4 |
| 5 | 4: yes | no | | | 4 |

```
number line:  2  3  4  5  6  7  8  9 ... 30
present:      ●  ●  ●  ●  ○  ○  ○  ●      ●
              └ run of 4 ┘           9 and 30 are runs of 1
```

## Complexity

- **Time:** O(n). Building the set is O(n); each number is visited by the inner `while` at most
  once overall, because counting only starts at run beginnings.
- **Space:** O(n) for the set.

Sorting and scanning is O(n log n). Starting a count from *every* number (no start check) is O(n²)
in the worst case.

## Common mistakes

- Forgetting the `x - 1 not in set` check: still correct, but O(n²) on a long run.
- Looping over `nums` instead of `num_set`: with many duplicates of a run start, the same run is
  walked again and again.
- Returning 1 for an empty list: the answer is 0.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [longest-consecutive-sequence](https://leetcode.com/problems/longest-consecutive-sequence/)
