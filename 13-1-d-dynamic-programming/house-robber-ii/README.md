# House Robber II

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #213

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Same as House Robber (no two neighbouring houses), but now the houses are arranged in a **circle**:
the first and the last house are also neighbours. Return the most money you can take.

```python
def rob(self, nums: List[int]) -> int
```

**Example:** `nums = [2, 9, 8, 3, 6]` → `15`. In a line the best was 2 + 8 + 6 = 16, but houses 0
and 4 now touch, so the best is 9 + 6 = 15.

## Key idea

The circle only adds one rule: house 0 and house n - 1 can't both be robbed. So **at least one of
them is left out**. Solve the line problem twice, once without the first house and once without
the last, and take the larger answer. Each run is the O(n) House Robber recurrence.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **One house only:** it has no neighbours, so return `nums[0]` (both slices would be empty).
2. **Solve without each end:** answer = `max(line(nums[1:]), line(nums[:-1]))`.
3. **Plain House Robber on a line:** `best(i) = max(best(i - 1), best(i - 2) + x)`.

## Visual

How the circle is split into two line problems:

```mermaid
flowchart TD
    A["Circle: 2, 9, 8, 3, 6"] --> B{"First and last touch"}
    B -->|"leave out first"| C["Line: 9, 8, 3, 6"]
    B -->|"leave out last"| D["Line: 2, 9, 8, 3"]
    C --> E["House Robber gives 15"]
    D --> F["House Robber gives 12"]
    E --> G["Answer = max = 15"]
    F --> G
```

The two dp arrays filling up:

| i | Line A `[9, 8, 3, 6]` | best A | Line B `[2, 9, 8, 3]` | best B |
|---|---|---|---|---|
| 0 | 9 | 9 | 2 | 2 |
| 1 | 8 | max(9, 0 + 8) = 9 | 9 | max(2, 0 + 9) = 9 |
| 2 | 3 | max(9, 9 + 3) = 12 | 8 | max(9, 2 + 8) = 10 |
| 3 | 6 | max(12, 9 + 6) = **15** | 3 | max(10, 9 + 3) = 12 |

## Complexity

- **Time:** O(n). Two linear passes.
- **Space:** O(n) as written because of the slices; O(1) if you pass index ranges instead.

Brute force over all valid subsets of a circle is O(2^n).

## Common mistakes

- Forgetting the single-house case: both slices become empty and you return 0.
- Excluding **both** ends at once: that can miss answers like `[5, 1, 1]` where the first house
  alone is best.
- Copying the line solution and forgetting the circle constraint.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [house-robber-ii](https://leetcode.com/problems/house-robber-ii/)
