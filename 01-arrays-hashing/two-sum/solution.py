"""
Two Sum | NeetCode 150 | Arrays & Hashing | Easy | LeetCode #1
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: for each number x, the partner we need is target - x. Remember every number
we've seen in a hash map (value -> index) so the partner check is O(1).
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Step 1: remember each value we've passed, mapped to its index
        seen = {}
        for i, x in enumerate(nums):
            # Step 2: the partner we need is target - x; check if we've seen it
            need = target - x
            if need in seen:
                return [seen[need], i]
            # Step 3: not found yet, so store x for later numbers to pair with
            seen[x] = i
        return []  # the problem guarantees one answer, so we never get here


if __name__ == "__main__":
    s = Solution()
    assert s.twoSum([3, 1, 4, 2], 6) == [2, 3]   # 4 + 2
    assert s.twoSum([5, 5], 10) == [0, 1]        # same value twice
    assert s.twoSum([-2, 7, 11, 9], 7) == [0, 3]  # negative numbers
    assert s.twoSum([1, 8, 3], 11) == [1, 2]
    print("all tests passed")
