"""
Maximum Subarray | NeetCode 150 | Greedy | Medium | LeetCode #53
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea (Kadane): walk left to right with the best sum of a subarray ending here.
If that running sum has gone negative it can only hurt whatever comes next,
so drop it and start fresh at the current number. Track the best sum seen.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        # Step 1: the answer is at least the first number (subarray can't be empty)
        best = nums[0]
        cur = 0
        for x in nums:
            # Step 2: a negative running sum is dead weight: throw it away
            if cur < 0:
                cur = 0
            # Step 3: extend the current subarray with x
            cur += x
            # Step 4: remember the best sum seen so far
            best = max(best, cur)
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxSubArray([-3, 4, -1, 2, -5, 3]) == 5  # [4, -1, 2]
    assert s.maxSubArray([-4, -2, -7]) == -2          # all negative: best single number
    assert s.maxSubArray([6]) == 6                    # single element
    assert s.maxSubArray([2, 3, 1]) == 6              # all positive: take everything
    assert s.maxSubArray([5, -9, 4, 4]) == 8          # restart after the -9
    print("all tests passed")
