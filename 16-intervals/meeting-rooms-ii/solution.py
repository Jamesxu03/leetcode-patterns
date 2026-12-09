"""
Meeting Rooms II | NeetCode 150 | Intervals | Medium | LeetCode #253
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the rooms needed is the largest number of meetings running at the same moment.
Sort start times and end times separately and sweep through the starts: before each
start, free a room for every meeting that has already ended. Track the peak.
Time O(n log n) for the sorts, space O(n).
"""
from typing import List


class Solution:
    # LeetCode premium problem; NeetCode's version. Meetings are [start, end] lists.
    def minMeetingRooms(self, intervals: List[List[int]]) -> int:
        # Step 1: sort the start times and the end times separately
        starts = sorted(iv[0] for iv in intervals)
        ends = sorted(iv[1] for iv in intervals)
        rooms = peak = 0
        e = 0
        for s in starts:
            # Step 2: free a room for every meeting that ended at or before this start
            while e < len(ends) and ends[e] <= s:
                rooms -= 1
                e += 1
            # Step 3: this meeting takes a room; remember the busiest moment
            rooms += 1
            peak = max(peak, rooms)
        return peak


if __name__ == "__main__":
    s = Solution()
    assert s.minMeetingRooms([]) == 0                                   # no meetings
    assert s.minMeetingRooms([[1, 4], [2, 6], [5, 8], [7, 9]]) == 2
    assert s.minMeetingRooms([[1, 10], [2, 3], [2, 4], [3, 5]]) == 3
    assert s.minMeetingRooms([[1, 2], [2, 3]]) == 1                     # back-to-back share a room
    assert s.minMeetingRooms([[5, 9]]) == 1
    assert s.minMeetingRooms([[1, 5], [1, 5], [1, 5]]) == 3             # identical meetings
    print("all tests passed")
