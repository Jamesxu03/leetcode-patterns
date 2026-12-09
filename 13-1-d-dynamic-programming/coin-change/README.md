# Coin Change

**NeetCode 150** · 1-D Dynamic Programming · Medium · LeetCode #322

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have coin values `coins` and an unlimited number of each. Using as **few coins as possible**,
make exactly `amount`. Return that number of coins, or `-1` if the amount can't be made.

```python
def coinChange(self, coins: List[int], amount: int) -> int
```

**Example:** `coins = [1, 3, 4]`, `amount = 6` → `2` (3 + 3). Greedy "biggest coin first" would
take 4 + 1 + 1 = 3 coins.

## Key idea

Greedy fails, so think about the **last coin**: if it is `c`, the rest is the best way to make
`amount - c`. So `dp[a] = 1 + min(dp[a - c])` over every coin `c <= a`. Fill `dp` from 0 upwards,
so the smaller amounts are ready when needed. Plain recursion without a cache explores the same
amounts again and again (exponential).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Initialise:** `dp[0] = 0`; every other amount starts at `amount + 1`, a value meaning
   "impossible" (you never need more than `amount` coins).
2. **Try each last coin:** for `a = 1..amount` and every coin `c <= a`,
   `dp[a] = min(dp[a], dp[a - c] + 1)`.
3. **Answer:** `dp[amount]`, or `-1` if it is still "impossible".

## Visual

Which cells `dp 6` looks at (edge label = the last coin):

```mermaid
flowchart LR
    D5["dp 5 = 2"] -->|"coin 1: 3 coins"| D6["dp 6 = 2"]
    D3["dp 3 = 1"] -->|"coin 3: 2 coins, best"| D6
    D2["dp 2 = 2"] -->|"coin 4: 3 coins"| D6
    D0["dp 0 = 0"] -->|"coin 3"| D3
```

The dp array filling up for `coins = [1, 3, 4]`, `amount = 6`:

| a | with coin 1 | with coin 3 | with coin 4 | dp[a] |
|---|---|---|---|---|
| 0 | | | | 0 |
| 1 | dp[0] + 1 = 1 | | | 1 |
| 2 | dp[1] + 1 = 2 | | | 2 |
| 3 | dp[2] + 1 = 3 | dp[0] + 1 = 1 | | 1 |
| 4 | dp[3] + 1 = 2 | dp[1] + 1 = 2 | dp[0] + 1 = 1 | 1 |
| 5 | dp[4] + 1 = 2 | dp[2] + 1 = 3 | dp[1] + 1 = 2 | 2 |
| 6 | dp[5] + 1 = 3 | dp[3] + 1 = 2 | dp[2] + 1 = 3 | **2** |

```
dp:  [0, 1, 2, 1, 1, 2, 2]
a:    0  1  2  3  4  5  6
```

## Complexity

- **Time:** O(amount · len(coins)). Every amount tries every coin.
- **Space:** O(amount). The dp array.

Brute force recursion (try every coin at every level) is exponential in `amount`.

## Common mistakes

- Using a greedy "largest coin first" approach.
- Using `float("inf")` and then returning it instead of `-1`.
- Forgetting `amount = 0` → `0` coins (not `-1`).
- Mixing this up with "number of ways" (Coin Change II), which adds instead of taking a min.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [coin-change](https://leetcode.com/problems/coin-change/)
