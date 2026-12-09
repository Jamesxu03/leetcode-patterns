"""
House Robber | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #198
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: at each house you either skip it (keep the best so far) or rob it (add its money
to the best from two houses back). best(i) = max(best(i - 1), best(i - 2) + nums[i]).
Only the last two values are needed.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        # Step 1: best loot ending two houses back and one house back (none yet)
        two_back, one_back = 0, 0
        for x in nums:
            # Step 2: skip this house (one_back) or rob it (two_back + x)
            two_back, one_back = one_back, max(one_back, two_back + x)
        # Step 3: one_back is the best over all houses
        return one_back


if __name__ == "__main__":
    s = Solution()
    assert s.rob([5]) == 5
    assert s.rob([1, 2]) == 2
    assert s.rob([2, 9, 8, 3, 6]) == 16       # 2 + 8 + 6
    assert s.rob([10, 1, 1, 10]) == 20        # skip two in a row
    assert s.rob([0, 0, 0]) == 0
    print("all tests passed")
