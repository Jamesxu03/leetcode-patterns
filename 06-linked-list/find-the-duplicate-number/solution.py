"""
Find The Duplicate Number | NeetCode 150 | Linked List | Medium | LeetCode #287
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: read the array as a linked list where index i points to index nums[i].
Two indices point to the duplicate value, so the walk from index 0 enters a cycle
exactly at the duplicate. Floyd's algorithm finds a meeting point inside the cycle,
then a second walker from the start meets it at the cycle's entrance.
Time O(n), space O(1), and the array is not modified.
"""
from typing import List


class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # Step 1: slow moves one link, fast two links, until they meet inside the cycle
        slow = fast = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        # Step 2: a second walker from the start meets slow at the cycle entrance
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            # Step 3: the entrance is the value two indices point to: the duplicate
            if slow == slow2:
                return slow


if __name__ == "__main__":
    s = Solution()
    assert s.findDuplicate([1, 2, 3, 5, 4, 2]) == 2      # phase 1 meets at 3, answer is 2
    assert s.findDuplicate([2, 4, 1, 3, 1]) == 1
    assert s.findDuplicate([1, 1]) == 1                    # smallest input
    assert s.findDuplicate([3, 3, 3, 3]) == 3              # duplicate appears many times
    assert s.findDuplicate([1, 4, 4, 2, 4]) == 4
    assert s.findDuplicate([5, 1, 2, 3, 4, 5]) == 5        # duplicate is the largest value
    assert s.findDuplicate([2, 2, 2, 2, 2]) == 2
    print("all tests passed")
