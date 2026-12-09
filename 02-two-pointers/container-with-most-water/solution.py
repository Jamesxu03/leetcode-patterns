"""
Container With Most Water | NeetCode 150 | Two Pointers | Medium | LeetCode #11
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: start with the widest container (first and last line). The area is limited by
the shorter line, so moving the taller one inward can never help: always move the
shorter side and keep the best area seen.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        # Step 1: start with the widest possible container
        l, r = 0, len(height) - 1
        best = 0
        while l < r:
            # Step 2: area = width times the shorter of the two lines
            area = (r - l) * min(height[l], height[r])
            best = max(best, area)
            # Step 3: move the shorter line inward (the taller one can't do better here)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return best


if __name__ == "__main__":
    s = Solution()
    assert s.maxArea([2, 5, 1, 4, 3]) == 9          # lines at index 1 and 4
    assert s.maxArea([1, 1]) == 1                   # smallest input
    assert s.maxArea([4, 4, 4, 4]) == 12            # all equal: use the ends
    assert s.maxArea([1, 9, 1, 1, 9, 1]) == 27      # two tall lines in the middle
    assert s.maxArea([0, 0, 0]) == 0                # no water at all
    print("all tests passed")
