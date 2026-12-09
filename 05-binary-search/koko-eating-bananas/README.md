# Koko Eating Bananas

**NeetCode 150** · Binary Search · Medium · LeetCode #875

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

There are several piles of bananas, `piles[i]` in pile `i`, and `h` hours available (at least one
hour per pile). Koko picks an eating speed `k` bananas per hour. Each hour she eats from one pile
only: up to `k` bananas, and if the pile has fewer left she finishes it and waits for the next hour.
Find the smallest whole number `k` that lets her finish every pile within `h` hours.

```python
def minEatingSpeed(self, piles: List[int], h: int) -> int
```

**Example:** `piles = [4, 9, 6]`, `h = 5` → `5`. At speed 5 she needs 1 + 2 + 2 = 5 hours. At speed
4 she'd need 1 + 3 + 2 = 6 hours, which is too many.

## Key idea

We aren't searching *in* an array, we're searching **over possible answers**. Speeds range from 1
to `max(piles)` (eating faster than the biggest pile never helps). Higher speed never needs more
hours, so the question "is speed `k` fast enough?" is *no, no, ..., no, yes, yes, ...*. Binary search
finds the first *yes*. Trying every speed from 1 upward costs O(n · max(piles)).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Answer range:** `l = 1`, `r = max(piles)`, and `res = r` (always fast enough).
2. **Hours at speed k:** each pile takes `ceil(p / k)` hours, computed as `(p + k - 1) // k`.
3. **Narrow the range:** if `hours <= h`, speed `k` works: save it in `res` and look for something
   slower (`r = k - 1`). Otherwise it's too slow: `l = k + 1`.

## Visual

```mermaid
flowchart TD
    A["l = 1, r = max pile, res = r"] --> B{"l at most r?"}
    B -->|"no"| C["Return res"]
    B -->|"yes"| D["k = middle of l and r"]
    D --> E["hours = sum of ceil(p / k)"]
    E --> F{"hours at most h?"}
    F -->|"yes"| G["res = k, r = k - 1"]
    F -->|"no"| H["l = k + 1"]
    G --> B
    H --> B
```

Trace for `piles = [4, 9, 6]`, `h = 5`:

| Step | l | r | k | Hours per pile | Total | Fits in 5? | Update |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 9 | 5 | 1, 2, 2 | 5 | yes | `res = 5`, `r = 4` |
| 2 | 1 | 4 | 2 | 2, 5, 3 | 10 | no | `l = 3` |
| 3 | 3 | 4 | 3 | 2, 3, 2 | 7 | no | `l = 4` |
| 4 | 4 | 4 | 4 | 1, 3, 2 | 6 | no | `l = 5` |
| end | 5 | 4 | | | | | return 5 |

The search space is the speeds, not the piles:

```
speed k:   1   2   3   4   5   6   7   8   9
fits?      no  no  no  no  YES yes yes yes yes
                           ^ first yes = answer
```

## Complexity

- **Time:** O(n log m), where m = `max(piles)`: about log₂(m) guesses, each summing n piles.
- **Space:** O(1).

The brute force tries k = 1, 2, 3, ... until one fits: O(n · m).

## Common mistakes

- Using `p // k` instead of rounding **up**: a pile of 9 at speed 5 takes 2 hours, not 1.
- Starting `l` at 0: speed 0 causes a division by zero and is never valid.
- Returning `l` or `k` from the last iteration without thinking about which side of the boundary it
  is on; tracking `res` whenever a speed works avoids that.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [koko-eating-bananas](https://leetcode.com/problems/koko-eating-bananas/)
