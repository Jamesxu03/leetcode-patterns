"""
Insert Interval | NeetCode 150 | Intervals | Medium | LeetCode #57
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the list is already sorted and non-overlapping, so it splits into three runs:
intervals entirely left of the new one, intervals that overlap it (merge them all into
one), and intervals entirely to its right. One left-to-right pass handles all three.
Time O(n), space O(n) for the output.
"""
from typing import List


class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        start, end = newInterval
        i, n = 0, len(intervals)
        # Step 1: copy every interval that ends before the new one starts
        while i < n and intervals[i][1] < start:
            result.append(intervals[i])
            i += 1
        # Step 2: merge every interval that overlaps the new one
        while i < n and intervals[i][0] <= end:
            start = min(start, intervals[i][0])
            end = max(end, intervals[i][1])
            i += 1
        result.append([start, end])
        # Step 3: copy the rest, which all start after the merged interval ends
        result.extend(intervals[i:])
        return result


if __name__ == "__main__":
    s = Solution()
    assert s.insert([[1, 2], [4, 6], [8, 9], [11, 13]], [5, 10]) == [[1, 2], [4, 10], [11, 13]]
    assert s.insert([], [2, 3]) == [[2, 3]]                          # empty list
    assert s.insert([[3, 4]], [0, 1]) == [[0, 1], [3, 4]]            # goes first
    assert s.insert([[3, 4]], [6, 7]) == [[3, 4], [6, 7]]            # goes last
    assert s.insert([[1, 3]], [3, 5]) == [[1, 5]]                    # touching ends merge
    assert s.insert([[2, 3], [5, 6]], [1, 9]) == [[1, 9]]            # swallows everything
    print("all tests passed")
