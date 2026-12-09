"""
Non Overlapping Intervals | NeetCode 150 | Intervals | Medium | LeetCode #435
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: sort by start and walk through. When two intervals overlap, one must go; remove
the one that ends LATER, because the one that ends earlier leaves more room for the rest.
Count the removals.
Time O(n log n) for the sort, space O(n) for the sorted copy.
"""
from typing import List


class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        # Step 1: sort by start; prev_end is the end of the last interval we kept
        intervals = sorted(intervals)
        removed = 0
        prev_end = intervals[0][1]
        for start, end in intervals[1:]:
            if start >= prev_end:
                # Step 2: no overlap (touching is fine), keep it
                prev_end = end
            else:
                # Step 3: overlap: remove one, keep whichever ends first
                removed += 1
                prev_end = min(prev_end, end)
        return removed


if __name__ == "__main__":
    s = Solution()
    assert s.eraseOverlapIntervals([[1, 5], [2, 3], [4, 6], [6, 8]]) == 1      # drop [1, 5]
    assert s.eraseOverlapIntervals([[1, 2], [2, 3]]) == 0                      # touching is fine
    assert s.eraseOverlapIntervals([[1, 9], [1, 9], [1, 9]]) == 2              # duplicates
    assert s.eraseOverlapIntervals([[0, 1]]) == 0                              # single interval
    assert s.eraseOverlapIntervals([[1, 10], [2, 3], [4, 5], [6, 7]]) == 1     # one long one
    print("all tests passed")
