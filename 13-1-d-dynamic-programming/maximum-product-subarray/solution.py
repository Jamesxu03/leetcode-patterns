"""
Maximum Product Subarray | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #152
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a negative number turns the smallest product into the largest, so track both the
max and the min product of a subarray ending at each position. The new max/min comes
from: starting fresh at x, extending the old max, or extending the old min.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Step 1: max and min product of a subarray ending at index 0
        cur_max = cur_min = best = nums[0]
        for x in nums[1:]:
            # Step 2: start fresh at x, or extend the max, or extend the min
            candidates = (x, cur_max * x, cur_min * x)
            cur_max, cur_min = max(candidates), min(candidates)
            # Step 3: remember the best max seen anywhere
            best = max(best, cur_max)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxProduct([3, -1, 4]) == 4
    assert s.maxProduct([-2, 3, -4]) == 24             # two negatives cancel
    assert s.maxProduct([0, -3, 0]) == 0               # zeros reset
    assert s.maxProduct([-5]) == -5                    # single negative
    assert s.maxProduct([2, -5, -2, -4, 3]) == 24      # -2 * -4 * 3
    print("all tests passed")
