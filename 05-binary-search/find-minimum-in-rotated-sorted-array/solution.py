"""
Find Minimum In Rotated Sorted Array | NeetCode 150 | Binary Search | Medium | LeetCode #153
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: compare the middle with the right end. If nums[m] > nums[r], the drop (and
so the minimum) is to the right of m. Otherwise m..r is sorted, so the minimum is
m or something to its left. Shrink until one element is left.
Time O(log n), space O(1).
"""
from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Step 1: the minimum is always inside nums[l..r]
        l, r = 0, len(nums) - 1
        while l < r:
            m = (l + r) // 2
            # Step 2: middle bigger than the right end -> the drop is right of m
            if nums[m] > nums[r]:
                l = m + 1
            # Step 3: otherwise m..r is sorted, so the minimum is at m or to its left
            else:
                r = m
        # Step 4: one element left, and it is the minimum
        return nums[l]


if __name__ == "__main__":
    s = Solution()
    assert s.findMin([15, 18, 22, 3, 7, 11]) == 3
    assert s.findMin([6, 7, 1, 2, 3, 4, 5]) == 1
    assert s.findMin([1, 2, 3]) == 1          # not rotated at all
    assert s.findMin([2, 1]) == 1             # two elements
    assert s.findMin([5]) == 5                # single element
    assert s.findMin([9, 10, 11, 12, 2]) == 2  # minimum at the very end
    print("all tests passed")
