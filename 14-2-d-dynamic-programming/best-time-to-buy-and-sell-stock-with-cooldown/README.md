# Best Time to Buy And Sell Stock With Cooldown

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #309

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You see a stock's price for each day. You may trade as many times as you like, but you can own at
most one share at a time, and the day **right after a sale** you're not allowed to buy. What is
the most profit you can end up with? Doing nothing (profit 0) is always allowed.

```python
def maxProfit(self, prices: List[int]) -> int
```

**Example:** `prices = [1, 4, 2, 7, 1, 9]` → `11`: buy at 1, sell at 4 (+3), sit out the
cooldown day (price 2), skip 7, buy at 1, sell at 9 (+8).

## Key idea

The table is **day × state**. At the end of each day you're in one of three states: **hold** (you
own a share), **sold** (you sold today, so tomorrow is a cooldown) or **rest** (no share and free to
buy). Each state's best profit only depends on the previous day's three values, so the "2-D" table
shrinks to three numbers. Trying every buy/sell/skip choice per day is O(3^n); this is O(n).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Before day 0:** `hold = -inf` (can't own a share yet), `sold = 0`, `rest = 0`.
2. **Today's three states from yesterday's:**
   - `hold = max(hold, rest - p)`: keep the share, or buy today (only allowed from `rest`).
   - `sold = hold + p`: sell the share held yesterday.
   - `rest = max(rest, sold)`: stay idle, or come out of yesterday's cooldown.
3. **Today becomes yesterday:** assign all three at once so no update sees a half-updated value.
4. **Answer:** `max(sold, rest)`. Ending while holding a share is never best.

## Visual

The state machine behind the table (each arrow is one day passing):

```mermaid
flowchart LR
    A["before day 0: rest = 0, hold impossible"] --> R("rest: no share, can buy")
    R -->|"buy: minus price"| H("hold: own a share")
    R -->|"wait"| R
    H -->|"wait"| H
    H -->|"sell: plus price"| S("sold: cooldown tomorrow")
    S -->|"forced wait"| R
    R --> E["last day: answer = max of sold and rest"]
    S --> E
```

DP table (day × state) for `prices = [2, 4, 1, 5, 3, 6]`:

| Day | Price | hold | sold | rest | What happened |
|---|---|---|---|---|---|
| 0 | 2 | −2 | −inf | 0 | buy at 2 |
| 1 | 4 | −2 | 2 | 0 | selling now would give 2 |
| 2 | 1 | −1 | −1 | 2 | better to hold a share bought at 1; rest picks up yesterday's sale |
| 3 | 5 | −1 | 4 | 2 | sell the 1-share at 5 |
| 4 | 3 | −1 | 2 | 4 | rest picks up the 4 |
| 5 | 6 | −1 | **5** | 4 | sell the 1-share at 6 |

Answer = `max(sold, rest) = max(5, 4) = 5` (buy at 1, sell at 6).

```
cell (day d, state) reads only row d-1:
  hold[d] ← hold[d-1], rest[d-1]
  sold[d] ← hold[d-1]
  rest[d] ← rest[d-1], sold[d-1]
```

## Complexity

- **Time:** O(n). Three constant-time updates per day.
- **Space:** O(1). Only yesterday's three values are kept.

The memoised DFS version with states `(day, can_buy)` is also O(n) time but O(n) space; the plain
recursion without memo is exponential.

## Common mistakes

- Updating `hold` and then using the **new** `hold` to compute `sold` on the same day (use temps
  or a tuple assignment).
- Letting a buy come from `sold` instead of `rest`: that skips the cooldown.
- Returning `max(hold, sold, rest)`: `hold` still has money tied up in a share.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [best-time-to-buy-and-sell-stock-with-cooldown](https://leetcode.com/problems/best-time-to-buy-and-sell-stock-with-cooldown/)
