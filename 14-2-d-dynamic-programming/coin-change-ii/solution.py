"""
Coin Change II | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #518
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the 2-D table is (coins allowed so far) x (amount). Adding coin c to the allowed set:
ways[a] = ways[a] without c (row above) + ways[a - c] with c (same row, to the left).
Looping coins on the outside counts each combination once, not once per ordering.
Only the current row is kept. Time O(len(coins) * amount), space O(amount).
"""
from typing import List


class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # Step 1: one way to make 0 (take no coins); no way to make anything else yet
        ways = [0] * (amount + 1)
        ways[0] = 1
        # Step 2: allow coins one at a time (outer loop = no double counting of orders)
        for c in coins:
            # Step 3: left to right, so ways[a - c] already includes using c again
            for a in range(c, amount + 1):
                ways[a] += ways[a - c]
        # Step 4: the last cell counts combinations for the full amount
        return ways[amount]


if __name__ == "__main__":
    s = Solution()
    assert s.change(6, [1, 3, 4]) == 4   # 1x6, 3+1+1+1, 3+3, 4+1+1
    assert s.change(0, [2, 7]) == 1      # amount 0: the empty combination
    assert s.change(3, [2]) == 0         # impossible
    assert s.change(10, [10]) == 1
    assert s.change(5, [5, 2, 1]) == 4   # coin order in the input doesn't matter
    print("all tests passed")
