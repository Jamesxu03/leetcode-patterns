"""
Min Cost Climbing Stairs | NeetCode 150 | 1-D Dynamic Programming | Easy | LeetCode #746
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: let dp(i) be the cheapest way to stand on step i (the top is step n). You get to
step i from i - 1 by paying cost[i - 1], or from i - 2 by paying cost[i - 2], so
dp(i) = min(dp(i - 1) + cost[i - 1], dp(i - 2) + cost[i - 2]), with dp(0) = dp(1) = 0.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Step 1: starting on step 0 or step 1 is free
        two_back, one_back = 0, 0
        # Step 2: reach step i from i - 1 or i - 2, paying the step you leave from
        for i in range(2, len(cost) + 1):
            two_back, one_back = one_back, min(one_back + cost[i - 1], two_back + cost[i - 2])
        # Step 3: the top is step len(cost)
        return one_back


if __name__ == "__main__":
    s = Solution()
    assert s.minCostClimbingStairs([5, 10]) == 5                 # pay step 0, jump 2
    assert s.minCostClimbingStairs([10, 5]) == 5                 # start on step 1
    assert s.minCostClimbingStairs([3, 2, 4, 1]) == 3
    assert s.minCostClimbingStairs([1, 100, 1, 1, 100, 1]) == 4  # dodge the 100s
    assert s.minCostClimbingStairs([0, 0, 0]) == 0
    print("all tests passed")
