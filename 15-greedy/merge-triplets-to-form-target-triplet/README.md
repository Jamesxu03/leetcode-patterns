# Merge Triplets to Form Target Triplet

**NeetCode 150** · Greedy · Medium · LeetCode #1899

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have a list of triplets (lists of 3 integers) and one `target` triplet. A merge combines two
triplets into one by taking the larger value in each of the three positions, and you may merge as
many times as you like. Can you end up with a triplet exactly equal to `target`?

```python
def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool
```

**Example:** `triplets = [[2, 5, 1], [1, 1, 1]]`, `target = [2, 3, 1]` → `False`. The only way to get
the 2 is the first triplet, but it brings a 5 into the middle, and merging can never lower it.

## Key idea

Merging only ever **raises** values. So a triplet with any value bigger than the target in the same
position is poison: using it makes that position too big forever, and it's skipped. Every other
triplet is harmless to merge, because it can't push anything past the target. So merge all the safe
ones (in effect) and check whether, between them, each of the 3 positions hits the target exactly.
Trying every subset of triplets to merge would be O(2^n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Track matched positions:** `matched = set()`.
2. **Skip overshooters:** if any `t[k] > target[k]`, ignore `t`.
3. **Mark exact hits:** for each position `k` where `t[k] == target[k]`, add `k` to `matched`.
4. **Answer:** `len(matched) == 3`.

## Visual

```mermaid
flowchart TD
    A["matched = empty set"] --> B["take next triplet t"]
    B --> C{"any value of t above target?"}
    C -->|"yes"| D["skip t"]
    C -->|"no"| E["add every position where t equals target"]
    D --> F{"more triplets?"}
    E --> F
    F -->|"yes"| B
    F -->|"no"| G{"all 3 positions matched?"}
    G -->|"yes"| H["return True"]
    G -->|"no"| I["return False"]
```

Trace for `triplets = [[1, 4, 2], [3, 1, 6], [3, 2, 2]]`, `target = [3, 4, 2]`:

| Step | t | Overshoots? | Positions equal to target | matched |
|---|---|---|---|---|
| 1 | `[1, 4, 2]` | no | 1, 2 | {1, 2} |
| 2 | `[3, 1, 6]` | **yes** (6 > 2) | skipped | {1, 2} |
| 3 | `[3, 2, 2]` | no | 0, 2 | {0, 1, 2} |
| 4 | | | | size 3 → **True** |

```
  [1, 4, 2]
  [3, 2, 2]
  ─────────  max per position
  [3, 4, 2]  = target ✓
```

## Complexity

- **Time:** O(n). Constant work per triplet.
- **Space:** O(1). The set holds at most 3 positions.

Brute force tries every subset of triplets: O(2^n).

## Common mistakes

- Merging an overshooting triplet because it matches the target somewhere else.
- Requiring a single triplet to match all three positions: different triplets can cover different ones.
- Checking `>=` instead of `>` for the overshoot test, which throws away exact matches.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [merge-triplets-to-form-target-triplet](https://leetcode.com/problems/merge-triplets-to-form-target-triplet/)
