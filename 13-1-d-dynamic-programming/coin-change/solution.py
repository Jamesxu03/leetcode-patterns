"""
Coin Change | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #322
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[a] = fewest coins that add up to a. The last coin used is some c, so
dp[a] = 1 + min(dp[a - c]) over coins c <= a. Fill dp from 0 up to amount.
Time O(amount * len(coins)), space O(amount).
"""
from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        # Step 1: dp[0] = 0; every other amount starts as "impossible" (amount + 1)
        impossible = amount + 1
        dp = [0] + [impossible] * amount
        # Step 2: for each amount, try finishing with each coin
        for a in range(1, amount + 1):
            for c in coins:
                if c <= a:
                    dp[a] = min(dp[a], dp[a - c] + 1)
        # Step 3: still impossible means no combination works
        return dp[amount] if dp[amount] != impossible else -1


if __name__ == "__main__":
    s = Solution()
    assert s.coinChange([1, 3, 4], 6) == 2        # 3 + 3 (greedy 4 + 1 + 1 uses 3)
    assert s.coinChange([2], 3) == -1             # odd amount, even coin
    assert s.coinChange([5], 0) == 0              # nothing to pay
    assert s.coinChange([1], 7) == 7
    assert s.coinChange([2, 5, 10], 27) == 4      # 10 + 10 + 5 + 2
    print("all tests passed")
