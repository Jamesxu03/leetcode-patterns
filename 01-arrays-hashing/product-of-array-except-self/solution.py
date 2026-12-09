"""
Product of Array Except Self | NeetCode 150 | Arrays & Hashing | Medium | LeetCode #238
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the answer at i is (product of everything left of i) * (product of everything
right of i). A left-to-right pass writes the prefix products into the output, then a
right-to-left pass multiplies in the suffix products. No division needed.
Time O(n), space O(1) extra (the output list doesn't count).
"""
from typing import List


class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        # Step 1: start every answer at 1
        res = [1] * n
        # Step 2: left pass: res[i] = product of nums[0..i-1]
        prefix = 1
        for i in range(n):
            res[i] = prefix
            prefix *= nums[i]
        # Step 3: right pass: multiply res[i] by product of nums[i+1..n-1]
        suffix = 1
        for i in range(n - 1, -1, -1):
            res[i] *= suffix
            suffix *= nums[i]
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.productExceptSelf([2, 3, 4, 5]) == [60, 40, 30, 24]
    assert s.productExceptSelf([3, 0, 2]) == [0, 6, 0]          # one zero
    assert s.productExceptSelf([0, 4, 0]) == [0, 0, 0]          # two zeros
    assert s.productExceptSelf([-1, 2]) == [2, -1]              # smallest size, negative
    assert s.productExceptSelf([1, 1, 1, 1]) == [1, 1, 1, 1]
    print("all tests passed")
