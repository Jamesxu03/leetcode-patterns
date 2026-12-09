# 1-D Dynamic Programming

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The question asks for a **count of ways**, a **min/max**, or a **yes/no "is it possible"** over
  a sequence (stairs, houses, a string, an amount).
- A choice at position `i` only depends on answers for a few **smaller** positions or amounts.
- Plain recursion would solve the same sub-question over and over (overlapping subproblems).
- Greedy looks tempting but a small counterexample breaks it (Coin Change, Word Break).

## Core idea
Name a state with one index, for example `dp[i]` = "the answer for the first `i` items" or "the
best that ends at `i`". Write how `dp[i]` is built from earlier cells by looking at the **last
decision** (last step, last coin, last word, rob or skip this house). Set the base cases, then fill
the array in an order where every cell's inputs are already done. If a cell only looks back one or
two places, two variables replace the whole array.

## How it runs
The fill loop. Each cell reads only cells that were filled before it:

```mermaid
flowchart TD
    A["Define dp at i in words"] --> B["Write the recurrence from the last decision"]
    B --> C["Set base cases, like dp 0"]
    C --> D["i = first index not set"]
    D --> E["dp at i = combine earlier cells"]
    E --> F{"i is the last index?"}
    F -->|"no"| G["i = i + 1"]
    G --> E
    F -->|"yes"| H["Read the answer: last cell or max over dp"]
```

## Code template
```python
def solve(items):
    n = len(items)
    # Step 1: base case(s); every other cell starts "unknown" / "impossible"
    dp = [0] * (n + 1)
    dp[0] = BASE
    # Step 2: fill in an order where dp's inputs are already known
    for i in range(1, n + 1):
        # Step 3: combine earlier cells using the last decision
        dp[i] = combine(dp[i - 1], dp[i - 2] if i >= 2 else BASE, items[i - 1])
    # Step 4: the answer is the last cell (or max(dp) when the best can end anywhere)
    return dp[n]
```

## Example walkthrough
[House Robber](house-robber/README.md) is the cleanest case. State: `best(i)` = most money from the
first `i + 1` houses. Last decision: rob house `i` (then add it to `best(i - 2)`) or skip it (keep
`best(i - 1)`). Its README fills the dp array for `[2, 9, 8, 3, 6]` row by row and draws which two
earlier cells each cell depends on; since only two cells are ever read, the final code keeps two
variables. [House Robber II](house-robber-ii/README.md) then reuses it twice for the circle.

## Common mistakes
- Wrong base case (`ways(0) = 0` instead of 1; forgetting `dp[0] = True` in Word Break).
- Off-by-one between "first `i` items" and "index `i`": the dp array often needs `n + 1` cells.
- Returning the last cell when the best answer can end anywhere (LIS needs `max(dp)`).
- In 0/1 knapsack style problems, looping the amount upwards, which reuses an item twice.

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Climbing Stairs](climbing-stairs/README.md) | Easy | ways(i) = ways(i - 1) + ways(i - 2), Fibonacci |
| [Min Cost Climbing Stairs](min-cost-climbing-stairs/README.md) | Easy | Cheapest way to stand on step i; top is one past the end |
| [House Robber](house-robber/README.md) | Medium | Rob i (best two back + x) or skip i (best one back) |
| [House Robber II](house-robber-ii/README.md) | Medium | Circle: run House Robber without the first, then without the last |
| [Longest Palindromic Substring](longest-palindromic-substring/README.md) | Medium | Expand around all 2n - 1 centres |
| [Palindromic Substrings](palindromic-substrings/README.md) | Medium | Expand around centres; every match counts one |
| [Decode Ways](decode-ways/README.md) | Medium | Last piece is one digit (not 0) or two digits (10 to 26) |
| [Coin Change](coin-change/README.md) | Medium | dp[a] = 1 + min over coins of dp[a - c] |
| [Maximum Product Subarray](maximum-product-subarray/README.md) | Medium | Track both max and min ending here; negatives swap them |
| [Word Break](word-break/README.md) | Medium | dp[i] true if a word ends at i and dp before it is true |
| [Longest Increasing Subsequence](longest-increasing-subsequence/README.md) | Medium | dp[i] = LIS ending at i; answer is max(dp) |
| [Partition Equal Subset Sum](partition-equal-subset-sum/README.md) | Medium | Subset sum to total / 2, loop sums downwards |
