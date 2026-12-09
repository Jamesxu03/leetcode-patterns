"""
Sliding Window Maximum | NeetCode 150 | Sliding Window | Hard | LeetCode #239
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep a deque of indices whose values are in decreasing order (a monotonic queue).
A new number pops every smaller number off the back, since those can never be a maximum
again. The front is the current maximum; drop it once it slides out of the window.
Time O(n), space O(k).
"""
from collections import deque
from typing import List


class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = deque()  # indices; their values are decreasing from front to back
        out = []
        for r in range(len(nums)):
            # Step 1: pop smaller values from the back, they can't be a max any more
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            # Step 2: add the new index at the back
            q.append(r)
            # Step 3: drop the front if it has slid out of the window [r - k + 1, r]
            if q[0] <= r - k:
                q.popleft()
            # Step 4: once the first full window is reached, the front is the max
            if r >= k - 1:
                out.append(nums[q[0]])
        return out


if __name__ == "__main__":
    s = Solution()
    assert s.maxSlidingWindow([4, 2, 12, 3, 8, 1], 3) == [12, 12, 12, 8]
    assert s.maxSlidingWindow([6], 1) == [6]                         # single element
    assert s.maxSlidingWindow([5, 3, 9], 3) == [9]                   # one window = whole list
    assert s.maxSlidingWindow([1, 2, 3, 4], 1) == [1, 2, 3, 4]       # k = 1: each element
    assert s.maxSlidingWindow([9, 8, 7, 6], 2) == [9, 8, 7]          # decreasing: front expires
    assert s.maxSlidingWindow([-3, -3, -1, -5], 2) == [-3, -1, -1]   # negatives and duplicates
    print("all tests passed")
