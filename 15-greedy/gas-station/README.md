# Gas Station

**NeetCode 150** · Greedy · Medium · LeetCode #134

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Petrol stations sit on a circular road. At station `i` you can pick up `gas[i]` units, and driving
on to station `i + 1` (wrapping round at the end) burns `cost[i]`. You start with an empty tank at
a station of your choice and drive clockwise. Return the starting station that lets you drive all
the way round, or `-1` if none does. When an answer exists, it's unique.

```python
def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int
```

**Example:** `gas = [3, 1, 1]`, `cost = [1, 2, 2]` → `0`. Starting at 0 the tank goes
3 − 1 = 2, then 2 + 1 − 2 = 1, then 1 + 1 − 2 = 0: you just make it.

## Key idea

Two facts. First, if total gas < total cost, no start can work; otherwise some start does. Second,
if you start at `s` and run dry while leaving station `i`, then **no** station between `s` and `i`
works either: each of them would arrive at `i` with no more fuel than you had (you reached them
with a tank of at least 0). So jump the start to `i + 1` and reset the tank. Simulating from every
start is O(n²); this is one pass.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Enough gas overall?** If `sum(gas) < sum(cost)`, return `-1`.
2. **Drive:** for each `i`, `tank += gas[i] - cost[i]`.
3. **Ran dry:** if `tank < 0`, restart at `start = i + 1` with `tank = 0`.
4. **Answer:** the last `start` standing.

## Visual

```mermaid
flowchart TD
    A{"total gas at least total cost?"} -->|"no"| B["return -1"]
    A -->|"yes"| C["start = 0, tank = 0"]
    C --> D["tank = tank + gas at i - cost at i"]
    D --> E{"tank less than 0?"}
    E -->|"yes"| F["start = i + 1, tank = 0"]
    E -->|"no"| G["keep going"]
    F --> H{"more stations?"}
    G --> H
    H -->|"yes"| D
    H -->|"no"| I["return start"]
```

Trace for `gas = [1, 5, 2, 4]`, `cost = [3, 2, 4, 1]` (totals 12 ≥ 10, so an answer exists):

| Step | i | gas − cost | tank after | Ran dry? | start |
|---|---|---|---|---|---|
| 1 | 0 | −2 | −2 | **yes** → reset | 1 |
| 2 | 1 | +3 | 3 | no | 1 |
| 3 | 2 | −2 | 1 | no | 1 |
| 4 | 3 | +3 | 4 | no | **1** |

```
       (−2)      (+3)      (−2)      (+3)
  → [s0] ───→ [s1] ───→ [s2] ───→ [s3] ───→ back to s0
                ↑ start here: tank 3, 1, 4, then 4 − 2 = 2 at s1 again ✓
```

## Complexity

- **Time:** O(n). Two sums and one pass.
- **Space:** O(1).

Brute force simulates a full lap from every station: O(n²).

## Common mistakes

- Skipping the total check and returning `start` even when the trip is impossible.
- Restarting at `start + 1` instead of `i + 1`: all stations up to `i` are ruled out, not just one.
- Simulating the wrap-around explicitly: not needed once the totals check passes.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [gas-station](https://leetcode.com/problems/gas-station/)
