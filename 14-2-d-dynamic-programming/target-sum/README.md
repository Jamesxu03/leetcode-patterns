# Target Sum

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #494

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a list of non-negative integers and a `target`. Put a `+` or a `-` in front of **every**
number, then add them all up. Count how many of the sign patterns land exactly on `target`.
Two patterns are different if any sign differs, even if the numbers involved are equal.

```python
def findTargetSumWays(self, nums: List[int], target: int) -> int
```

**Example:** `nums = [2, 2, 2]`, `target = 2` → `3`. Exactly one of the three 2s gets the minus
sign, and there are 3 ways to choose which.

## Key idea

The state is **(how many numbers used, running sum)**. Lots of different sign patterns reach the
same running sum after the same number of steps, and from there on they behave identically, so
keep only a **count per sum**. Each new number `x` sends every sum `s` to `s + x` and `s - x`,
carrying its count. Trying all 2^n sign patterns is exponential; the number of distinct sums is at
most `2 · sum(nums) + 1`.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start:** `ways = {0: 1}`: before any number, sum 0 is reached in one way.
2. **Branch every sum:** for each number `x`, build `nxt` where each `(total, count)` adds `count`
   to `nxt[total + x]` and to `nxt[total - x]`.
3. **Next row:** `ways = nxt`. Each dictionary is one row of the 2-D table (row = numbers used,
   column = running sum).
4. **Read the answer:** `ways.get(target, 0)`.

## Visual

How one row feeds the next:

```mermaid
flowchart TD
    A["row i: sum s reached in k ways"] --> B["take next number x"]
    B --> C["row i+1: sum s + x gets k more ways"]
    B --> D["row i+1: sum s - x gets k more ways"]
    C --> E{"more numbers left?"}
    D --> E
    E -->|"yes"| A
    E -->|"no"| F["answer = count at target"]
```

Table for `nums = [1, 2, 1]`, `target = 2` (rows = numbers used, columns = running sum, cells = ways):

| | −4 | −3 | −2 | −1 | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|---|---|---|---|
| **0 used** | | | | | 1 | | | | |
| **1 used (1)** | | | | 1 | | 1 | | | |
| **2 used (1, 2)** | | 1 | | 1 | | 1 | | 1 | |
| **3 used (1, 2, 1)** | 1 | | 2 | | 2 | | **2** | | 1 |

Trace of the `ways` dictionary:

| Step | x | `ways` after the step |
|---|---|---|
| 1 | | `{0: 1}` |
| 2 | 1 | `{-1: 1, 1: 1}` |
| 2 | 2 | `{-3: 1, -1: 1, 1: 1, 3: 1}` |
| 2 | 1 | `{-4: 1, -2: 2, 0: 2, 2: 2, 4: 1}` |
| 4 | | `ways[2] = 2` → answer **2** (`+1+2-1` and `-1+2+1`) |

## Complexity

- **Time:** O(n · S), where S = sum(nums): each row has at most 2S + 1 sums.
- **Space:** O(S) for the current and next dictionaries.

The brute force tries all 2^n sign patterns. (A neat alternative turns it into a subset-sum count
for `(sum + target) / 2`, but the row-of-sums version is easier to reason about.)

## Common mistakes

- Thinking zeros don't matter: `+0` and `-0` are different patterns, so each zero doubles the count.
- Updating the same dictionary you're iterating over instead of building a new one.
- Returning `ways[target]` on a plain dict when the target was never reached (KeyError).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [target-sum](https://leetcode.com/problems/target-sum/)
