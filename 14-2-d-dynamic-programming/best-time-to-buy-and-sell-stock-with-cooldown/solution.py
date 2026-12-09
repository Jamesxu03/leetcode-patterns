"""
Best Time to Buy And Sell Stock With Cooldown | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #309
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the DP table is day x state, with three states at the end of each day:
hold (own a share), sold (sold today, so tomorrow is cooldown) and rest (no share, free to buy).
Each day's three values depend only on the previous day's, so three variables are enough.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Step 1: before day 0: can't hold a share yet, and with no share profit is 0
        hold, sold, rest = float("-inf"), 0, 0
        for p in prices:
            # Step 2: compute today's three states from yesterday's
            new_hold = max(hold, rest - p)  # keep holding, or buy today (only from rest)
            new_sold = hold + p             # sell the share we were holding
            new_rest = max(rest, sold)      # stay idle, or finish yesterday's cooldown
            # Step 3: today becomes yesterday for the next price
            hold, sold, rest = new_hold, new_sold, new_rest
        # Step 4: ending while holding a share is never best, so take the better empty-handed state
        return int(max(sold, rest))


if __name__ == "__main__":
    s = Solution()
    assert s.maxProfit([2, 4, 1, 5, 3, 6]) == 5  # buy at 1, sell at 6
    assert s.maxProfit([1, 3, 2, 8]) == 7        # buy 1 sell 8 beats two trades with cooldown
    assert s.maxProfit([5]) == 0                 # one day: no trade possible
    assert s.maxProfit([9, 7, 4, 1]) == 0        # prices only fall
    assert s.maxProfit([1, 4, 2, 7, 1, 9]) == 11  # buy 1 sell 4, cooldown, buy 1 sell 9
    print("all tests passed")
