"""
Largest Rectangle In Histogram | NeetCode 150 | Stack | Hard | LeetCode #84
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep a stack of (start index, height) with heights increasing. When a shorter
bar arrives, every taller bar on top can't extend further right, so pop it and
measure its rectangle; the shorter bar inherits the leftmost popped start. Bars
left at the end extend all the way to the right edge.
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Step 1: stack of (start index, height), heights increasing bottom to top
        max_area = 0
        stack = []
        for i, h in enumerate(heights):
            start = i
            # Step 2: a shorter bar ends every taller bar on top; measure and pop them
            while stack and stack[-1][1] > h:
                idx, height = stack.pop()
                max_area = max(max_area, height * (i - idx))
                start = idx  # the new bar can reach back to where the popped bar started
            # Step 3: push the current bar with the earliest start it can reach
            stack.append((start, h))
        # Step 4: bars still on the stack reach the right edge
        n = len(heights)
        for idx, height in stack:
            max_area = max(max_area, height * (n - idx))
        return max_area


if __name__ == "__main__":
    s = Solution()
    assert s.largestRectangleArea([3, 1, 4, 5, 2]) == 8     # 4 and 5 -> height 4, width 2
    assert s.largestRectangleArea([2, 2, 2]) == 6           # equal heights
    assert s.largestRectangleArea([7]) == 7                 # a single bar
    assert s.largestRectangleArea([1, 2, 3, 4, 5]) == 9     # increasing: handled at the end
    assert s.largestRectangleArea([5, 4, 3, 2, 1]) == 9     # decreasing
    assert s.largestRectangleArea([0, 0]) == 0
    print("all tests passed")
