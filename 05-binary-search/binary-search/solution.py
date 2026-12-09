"""
Binary Search | NeetCode 150 | Binary Search | Easy | LeetCode #704
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the array is sorted, so comparing the target with the middle element tells
us which half cannot contain it. Throw that half away and repeat until the target
is found or the search range is empty.
Time O(log n), space O(1).
"""
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # Step 1: the target, if present, lies somewhere in nums[l..r]
        l, r = 0, len(nums) - 1
        while l <= r:
            # Step 2: look at the middle of the current range
            m = l + (r - l) // 2
            if nums[m] == target:
                return m
            # Step 3: discard the half that can't hold the target
            if nums[m] < target:
                l = m + 1
            else:
                r = m - 1
        # Step 4: the range is empty, so the target isn't there
        return -1


if __name__ == "__main__":
    s = Solution()
    nums = [-3, 0, 4, 8, 15, 21]
    assert s.search(nums, 21) == 5     # last element
    assert s.search(nums, -3) == 0     # first element
    assert s.search(nums, 8) == 3
    assert s.search(nums, 5) == -1     # missing, between two values
    assert s.search([7], 7) == 0       # single element
    assert s.search([7], 2) == -1
    print("all tests passed")
