"""
Best Time to Buy And Sell Stock | NeetCode 150 | Sliding Window | Easy | LeetCode #121
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: l is the buy day, r is the sell day. While prices go up from l, measure the profit.
As soon as r finds a price lower than the buy price, that day is a better buy, so jump
l to r. One pass, keep the best profit.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Step 1: buy on day 0, try selling from day 1
        l, r = 0, 1
        best = 0
        while r < len(prices):
            # Step 2: selling higher than we bought: measure the profit
            if prices[l] < prices[r]:
                best = max(best, prices[r] - prices[l])
            # Step 3: found a cheaper day: make it the new buy day
            else:
                l = r
            # Step 4: try the next sell day
            r += 1
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxProfit([8, 3, 6, 2, 7, 5]) == 5     # buy at 2, sell at 7
    assert s.maxProfit([9, 7, 4, 1]) == 0           # only falling: don't trade
    assert s.maxProfit([5]) == 0                    # a single day
    assert s.maxProfit([2, 2, 2]) == 0              # flat
    assert s.maxProfit([1, 10, 0, 4]) == 9          # best pair comes before the lowest price
    print("all tests passed")
