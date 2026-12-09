"""
Missing Number | NeetCode 150 | Bit Manipulation | Easy | LeetCode #268
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: XOR together every index 0..n and every value in the list. Each number that is
present appears twice (once as an index, once as a value) and cancels; the missing
number appears only once (as an index) and survives.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        # Step 1: start with n itself, the one index that has no list position
        res = len(nums)
        # Step 2: XOR in each index and each value; present numbers cancel in pairs
        for i, x in enumerate(nums):
            res ^= i ^ x
        # Step 3: the leftover is the number that appeared only once
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.missingNumber([4, 0, 1, 3]) == 2
    assert s.missingNumber([2, 0]) == 1
    assert s.missingNumber([1]) == 0                     # 0 is missing
    assert s.missingNumber([0]) == 1                     # n itself is missing
    assert s.missingNumber([4, 2, 0, 1, 5, 6]) == 3
    print("all tests passed")
