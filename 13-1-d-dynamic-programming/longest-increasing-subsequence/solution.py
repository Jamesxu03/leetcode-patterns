"""
Longest Increasing Subsequence | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #300
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i] = length of the longest strictly increasing subsequence that ENDS at nums[i].
It is 1 + the best dp[j] over earlier j with nums[j] < nums[i]. The answer is max(dp).
A faster O(n log n) version (keep the smallest tail for each length, binary search) is
lengthOfLISFast below.
Time O(n^2), space O(n).
"""
from bisect import bisect_left
from typing import List


class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # Step 1: every number alone is an increasing subsequence of length 1
        dp = [1] * len(nums)
        for i in range(len(nums)):
            # Step 2: extend the best subsequence ending at a smaller earlier number
            for j in range(i):
                if nums[j] < nums[i]:
                    dp[i] = max(dp[i], dp[j] + 1)
        # Step 3: the longest one can end anywhere
        return max(dp)

    def lengthOfLISFast(self, nums: List[int]) -> int:
        # tails[k] = smallest possible last value of an increasing subsequence of length k + 1
        tails = []
        for x in nums:
            pos = bisect_left(tails, x)  # first tail that is >= x
            if pos == len(tails):
                tails.append(x)          # x extends the longest subsequence
            else:
                tails[pos] = x           # x is a smaller tail for that length
        return len(tails)


if __name__ == "__main__":
    s = Solution()
    cases = [
        ([7], 1),                         # single number
        ([5, 4, 3], 1),                   # strictly decreasing
        ([1, 1, 1], 1),                   # equal values don't count as increasing
        ([3, 1, 4, 2, 5], 3),             # 1, 2, 5 (or 3, 4, 5)
        ([5, 2, 8, 6, 3, 6, 9, 7], 4),    # 2, 3, 6, 9
        ([0, 1, 2, 3], 4),                # already sorted
    ]
    for nums, expected in cases:
        assert s.lengthOfLIS(nums) == expected
        assert s.lengthOfLISFast(nums) == expected
    print("all tests passed")
