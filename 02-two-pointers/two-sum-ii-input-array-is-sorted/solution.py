"""
Two Sum II Input Array Is Sorted | NeetCode 150 | Two Pointers | Medium | LeetCode #167
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the list is sorted, so start with the smallest and largest numbers. If their sum
is too big, the largest can't be in the answer, so move r left; if it's too small, move
l right. The answer is returned 1-indexed.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Step 1: one pointer at each end of the sorted list
        l, r = 0, len(numbers) - 1
        while l < r:
            total = numbers[l] + numbers[r]
            # Step 2: too big, so drop the largest number by moving r left
            if total > target:
                r -= 1
            # Step 3: too small, so drop the smallest number by moving l right
            elif total < target:
                l += 1
            # Step 4: exact match: return 1-indexed positions
            else:
                return [l + 1, r + 1]
        return []  # the problem guarantees one answer, so we never get here


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([1, 4, 6, 9, 12], 15) == [3, 4]     # 6 + 9
    assert s.twoSum([3, 8], 11) == [1, 2]               # only two numbers
    assert s.twoSum([-5, -2, 0, 7], -7) == [1, 2]       # negatives
    assert s.twoSum([2, 2, 3], 4) == [1, 2]             # equal values
    assert s.twoSum([1, 2, 3, 10], 13) == [3, 4]        # answer at the right end
    print("all tests passed")
