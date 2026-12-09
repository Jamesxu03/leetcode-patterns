# Best Time to Buy And Sell Stock

**NeetCode 150** · Sliding Window · Easy · LeetCode #121

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

`prices[i]` is a stock's price on day `i`. You may buy once and then sell once on a **later**
day. Return the most money you can make; if every possible trade loses money, don't trade and
return 0.

```python
def maxProfit(self, prices: List[int]) -> int
```

**Example:** `prices = [8, 3, 6, 2, 7, 5]` → `5`: buy on day 3 at 2, sell on day 4 at 7.

## Key idea

For any sell day, the best buy day is the **cheapest day before it**. So scan once with a buy
pointer `l` and a sell pointer `r`: if `prices[r]` is lower than the current buy price, it's a
better buy for every future sell day, so move `l` there. Otherwise measure `prices[r] - prices[l]`.
Trying every buy/sell pair is O(n²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start the window:** buy day `l = 0`, sell day `r = 1`, `best = 0`.
2. **Price went up:** if `prices[l] < prices[r]`, update `best` with `prices[r] - prices[l]`.
3. **Cheaper day found:** otherwise set `l = r` (new buy day).
4. **Next sell day:** `r += 1` until the end.

## Visual

```mermaid
flowchart TD
    A["l = 0, r = 1, best = 0"] --> B{"r less than number of days?"}
    B -->|"no"| G["Return best"]
    B -->|"yes"| C{"price at l less than price at r?"}
    C -->|"yes"| D["best = max of best and price at r - price at l"]
    C -->|"no"| E["l = r, a cheaper buy day"]
    D --> F["r = r + 1"]
    E --> F
    F --> B
```

Trace for `prices = [8, 3, 6, 2, 7, 5]`:

| Step | l (price) | r (price) | Up? | Action | best |
|---|---|---|---|---|---|
| 1 | 0 (8) | 1 (3) | no | l → 1 | 0 |
| 2 | 1 (3) | 2 (6) | yes | profit 3 | 3 |
| 3 | 1 (3) | 3 (2) | no | l → 3 | 3 |
| 4 | 3 (2) | 4 (7) | yes | profit 5 | **5** |
| 5 | 3 (2) | 5 (5) | yes | profit 3 | 5 |

```
price
  8 | █
  7 | █           █
  6 | █     █     █
  5 | █     █     █  █
  4 | █     █     █  █
  3 | █  █  █     █  █
  2 | █  █  █  █  █  █
  1 | █  █  █  █  █  █
    +------------------
      0  1  2  3  4  5
               l  r        buy at 2 (day 3), sell at 7 (day 4) → 5
```

## Complexity

- **Time:** O(n). `r` walks the list once.
- **Space:** O(1).

The brute force tries every (buy, sell) pair: O(n²).

## Common mistakes

- Allowing a sell before the buy (e.g. `max(prices) - min(prices)` when the max comes first).
- Returning a negative number when prices only fall: the answer is 0.
- Starting `best` at `prices[1] - prices[0]`, which may be negative.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [best-time-to-buy-and-sell-stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
