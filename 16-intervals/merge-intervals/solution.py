"""
Merge Intervals | NeetCode 150 | Intervals | Medium | LeetCode #56
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: sort by start. Then an interval can only overlap the LAST merged interval, so walk
once: if it starts before the last one ends, stretch the last one; otherwise start a new one.
Time O(n log n) for the sort, space O(n) for the output.
"""
from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # Step 1: sort by start so overlapping intervals sit next to each other
        intervals = sorted(intervals, key=lambda iv: iv[0])
        merged = [list(intervals[0])]
        for start, end in intervals[1:]:
            if start <= merged[-1][1]:
                # Step 2: overlaps the last merged interval, so stretch it
                merged[-1][1] = max(merged[-1][1], end)
            else:
                # Step 3: a gap, so this interval starts a new group
                merged.append([start, end])
        return merged


if __name__ == "__main__":
    s = Solution()
    assert s.merge([[6, 8], [1, 4], [3, 5], [10, 12]]) == [[1, 5], [6, 8], [10, 12]]  # unsorted input
    assert s.merge([[2, 3]]) == [[2, 3]]                                # single interval
    assert s.merge([[1, 4], [4, 6]]) == [[1, 6]]                        # touching counts
    assert s.merge([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]              # nested inside
    assert s.merge([[5, 6], [1, 2]]) == [[1, 2], [5, 6]]                # no overlap at all
    print("all tests passed")
