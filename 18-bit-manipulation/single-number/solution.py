"""
Single Number | NeetCode 150 | Bit Manipulation | Easy | LeetCode #136
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: XOR all the numbers together. x ^ x = 0 and x ^ 0 = x, and XOR does not care
about order, so every pair cancels out and only the lonely number is left.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        # Step 1: start from 0, which changes nothing under XOR
        res = 0
        # Step 2: XOR every number in; pairs cancel each other out
        for x in nums:
            res ^= x
        # Step 3: what is left is the number without a partner
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.singleNumber([5, 3, 5]) == 3
    assert s.singleNumber([8]) == 8                         # single element
    assert s.singleNumber([6, 1, 2, 1, 2]) == 6             # answer first
    assert s.singleNumber([-4, 9, -4]) == 9                 # negatives cancel too
    assert s.singleNumber([0, 7, 7]) == 0                   # the single one is 0
    assert s.singleNumber([10, -3, 10, 2, 2]) == -3
    print("all tests passed")
