"""
Burst Balloons | NeetCode 150 | 2-D Dynamic Programming | Hard | LeetCode #312
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: pick the balloon k that is burst LAST inside a range l..r. When it pops, its
neighbours are the fixed walls just outside the range, so it earns
vals[l-1] * vals[k] * vals[r+1], and the left and right parts become independent sub-ranges.
dp[l][r] = best over k. Fill short ranges first.
Time O(n^3), space O(n^2).
"""
from typing import List


class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # Step 1: pad with a 1 on each side so the edges have a neighbour to multiply by
        vals = [1] + nums + [1]
        n = len(nums)
        # dp[l][r] = best coins for bursting every balloon in vals[l..r] (1-based, inclusive)
        dp = [[0] * (n + 2) for _ in range(n + 2)]
        # Step 2: grow the range length from 1 to n, so smaller ranges are always ready
        for length in range(1, n + 1):
            for l in range(1, n - length + 2):
                r = l + length - 1
                # Step 3: try every k as the LAST balloon burst in l..r
                for k in range(l, r + 1):
                    coins = vals[l - 1] * vals[k] * vals[r + 1]  # walls outside the range
                    coins += dp[l][k - 1] + dp[k + 1][r]          # the two independent sides
                    dp[l][r] = max(dp[l][r], coins)
        # Step 4: the whole row of balloons
        return dp[1][n]


if __name__ == "__main__":
    s = Solution()
    assert s.maxCoins([2, 4, 3]) == 33  # burst 4, then 2, then 3
    assert s.maxCoins([7]) == 7           # 1 * 7 * 1
    assert s.maxCoins([]) == 0            # nothing to burst
    assert s.maxCoins([1, 1, 1]) == 3
    assert s.maxCoins([5, 2]) == 15       # burst 2 first (10), then 5 (5)
    print("all tests passed")
