"""
House Robber II | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #213
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the houses form a circle, so the first and last houses can't both be robbed.
Either the first is left out or the last is left out, and each case is plain
House Robber on a line. Take the better of the two.
Time O(n), space O(1) extra (the slices cost O(n) but could be index ranges).
"""
from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        # Step 1: one house only: it has no neighbours, rob it
        if len(nums) == 1:
            return nums[0]
        # Step 2: first and last are neighbours, so solve without each of them
        return max(self._rob_line(nums[1:]), self._rob_line(nums[:-1]))

    def _rob_line(self, houses: List[int]) -> int:
        # Step 3: plain House Robber on a straight line
        two_back, one_back = 0, 0
        for x in houses:
            two_back, one_back = one_back, max(one_back, two_back + x)
        return one_back


if __name__ == "__main__":
    s = Solution()
    assert s.rob([7]) == 7                    # single house
    assert s.rob([3, 4]) == 4                 # two houses are neighbours
    assert s.rob([5, 1, 1, 5]) == 6           # can't take both 5s on a circle
    assert s.rob([2, 9, 8, 3, 6]) == 15       # line answer 16 uses first and last
    assert s.rob([4, 1, 2, 7, 5, 3, 1]) == 14
    print("all tests passed")
