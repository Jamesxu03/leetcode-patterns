"""
Search In Rotated Sorted Array | NeetCode 150 | Binary Search | Medium | LeetCode #33
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: cut the range at the middle and at least one half is plain sorted. Check
whether the target falls inside that sorted half's value range: if yes search
there, otherwise search the other half.
Time O(log n), space O(1).
"""
from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l <= r:
            # Step 1: check the middle
            m = (l + r) // 2
            if nums[m] == target:
                return m
            # Step 2: left half l..m is sorted
            if nums[l] <= nums[m]:
                if nums[l] <= target < nums[m]:
                    r = m - 1          # target is inside the sorted left half
                else:
                    l = m + 1
            # Step 3: otherwise the right half m..r is sorted
            else:
                if nums[m] < target <= nums[r]:
                    l = m + 1          # target is inside the sorted right half
                else:
                    r = m - 1
        # Step 4: not found
        return -1


if __name__ == "__main__":
    s = Solution()
    nums = [20, 25, 2, 5, 9, 14, 17]
    assert s.search(nums, 25) == 1     # right half sorted, target is left
    assert s.search(nums, 14) == 5     # right half sorted, target inside it
    assert s.search(nums, 20) == 0
    assert s.search(nums, 2) == 2      # the minimum
    assert s.search(nums, 6) == -1     # missing
    assert s.search([15, 18, 22, 3, 7, 11], 11) == 5   # left half sorted twice
    assert s.search([4], 4) == 0 and s.search([4], 1) == -1
    assert s.search([1, 3], 3) == 1    # not rotated
    print("all tests passed")
