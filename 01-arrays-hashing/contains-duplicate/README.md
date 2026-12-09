# Contains Duplicate

**NeetCode 150** · Arrays & Hashing · Easy · LeetCode #217

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You're given a list of integers. Answer one yes/no question: does any value show up more than
once? Return `True` if some value repeats, `False` if every value is unique.

```python
def containsDuplicate(self, nums: List[int]) -> bool
```

**Example:** `nums = [4, 9, 2, 9]` → `True`, because `9` is at index 1 and again at index 3.

## Key idea

A **set** answers "have I seen this value before?" in O(1). Walk the list once, check the set,
then add the value. Comparing every pair instead is O(n²), and sorting first is O(n log n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start with an empty set:** `seen = set()`.
2. **Check for a repeat:** for each `x`, if `x` is in `seen`, return `True` right away.
3. **Remember x:** otherwise `seen.add(x)` and move on.
4. **No repeat found:** after the loop, return `False`.

## Visual

```mermaid
flowchart TD
    A["Start: seen is an empty set"] --> B{"Any numbers left?"}
    B -->|"no"| F["Return False"]
    B -->|"yes"| C["Take next number x"]
    C --> D{"Is x in seen?"}
    D -->|"yes"| E["Return True"]
    D -->|"no"| G["Add x to seen"]
    G --> B
```

Trace for `nums = [4, 9, 2, 9]`:

| Step | x | `seen` before the check | In `seen`? | Action |
|---|---|---|---|---|
| 1 | 4 | `{}` | no | add 4 |
| 2 | 9 | `{4}` | no | add 9 |
| 3 | 2 | `{4, 9}` | no | add 2 |
| 4 | 9 | `{4, 9, 2}` | **yes** | return `True` |

```
nums:   [ 4 ,  9 ,  2 ,  9 ]
               ↑         ↑
               └── same ─┘
```

## Complexity

- **Time:** O(n). One pass, and each set lookup or insert is O(1) on average.
- **Space:** O(n). In the worst case (no repeats) the set holds every value.

The brute force (compare every pair) is O(n²) time and O(1) space. Sorting and checking
neighbours is O(n log n) time.

## Common mistakes

- Writing `return len(set(nums)) != len(nums)`: correct, but it always builds the full set and
  can't stop early at the first repeat. Fine to mention, just know the trade-off.
- Using a list instead of a set for `seen`: `x in list` is O(n), which makes the whole thing O(n²).
- Returning `False` inside the loop by accident (wrong indentation), so only the first value is checked.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [contains-duplicate](https://leetcode.com/problems/contains-duplicate/)
