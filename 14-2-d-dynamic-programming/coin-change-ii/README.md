# Coin Change II

**NeetCode 150** · 2-D Dynamic Programming · Medium · LeetCode #518

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have unlimited coins of a few denominations and a target `amount`. Count the different
**combinations** of coins that add up to exactly that amount. Order doesn't matter: `1 + 2` and
`2 + 1` are the same combination. Making 0 counts as one way (use no coins).

```python
def change(self, amount: int, coins: List[int]) -> int
```

**Example:** `amount = 6`, `coins = [1, 3, 4]` → `4`: `1+1+1+1+1+1`, `3+1+1+1`, `3+3`, `4+1+1`.

## Key idea

Think of a table with one row per coin allowed so far and one column per amount. When coin `c`
joins, the ways to make `a` = ways **without** `c` (row above) + ways that use **at least one** `c`
(same row, column `a - c`). Because coins are added one at a time in the outer loop, each combination
is built in one fixed coin order, so it's counted once. Looping amounts on the outside instead would
count permutations. Brute-force recursion over every choice is exponential.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Base:** `ways[0] = 1`, every other amount 0 (the "no coins yet" row).
2. **Allow coins one at a time:** outer loop over `coins`.
3. **Left to right:** for each `a` from `c` to `amount`, `ways[a] += ways[a - c]`. Going left to right
   means `ways[a - c]` already includes extra copies of `c`, which is what unlimited coins need.
4. **Answer:** `ways[amount]`.

The single array is the table rolled into one row: before the update it holds the row above.

## Visual

Dependencies of one cell:

```mermaid
flowchart TD
    A["cell: coin row c, amount a"] --> B["row above, same amount a"]
    A --> C["same row, amount a - c"]
    B --> D["ways without coin c"]
    C --> E["ways using at least one c"]
    D --> F["value = above + left by c"]
    E --> F
```

Filled table for `amount = 6`, `coins = [1, 3, 4]` (each row = state of `ways` after adding that coin):

| | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| **none** | 1 | 0 | 0 | 0 | 0 | 0 | 0 |
| **+1** | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| **+3** | 1 | 1 | 1 | 2 | 2 | 2 | 3 |
| **+4** | 1 | 1 | 1 | 2 | 3 | 3 | **4** |

Trace of the coin-3 row:

| a | ways[a] before (row above) | ways[a − 3] (this row) | ways[a] after |
|---|---|---|---|
| 3 | 1 | ways[0] = 1 | 2 |
| 4 | 1 | ways[1] = 1 | 2 |
| 5 | 1 | ways[2] = 1 | 2 |
| 6 | 1 | ways[3] = 2 (already updated) | 3 |

## Complexity

- **Time:** O(len(coins) · amount). Each cell is one addition.
- **Space:** O(amount). One row is reused.

Brute-force recursion (take this coin again or move to the next coin) is exponential without memo.

## Common mistakes

- Swapping the loops (amount outside, coins inside): that counts `1+3` and `3+1` separately.
- Forgetting `ways[0] = 1`, which makes every cell 0.
- Iterating amounts right to left: that's the 0/1 version (each coin at most once).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [coin-change-ii](https://leetcode.com/problems/coin-change-ii/)
