"""
Meeting Rooms | NeetCode 150 | Intervals | Easy | LeetCode #252
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: one person can attend everything only if no two meetings overlap. After sorting
by start time, any overlap must show up between two neighbouring meetings, so one pass
over neighbours is enough.
Time O(n log n) for the sort, space O(n) for the sorted copy.
"""
from typing import List


class Solution:
    # LeetCode premium problem; NeetCode's version. Meetings are [start, end] lists.
    def canAttendMeetings(self, intervals: List[List[int]]) -> bool:
        # Step 1: sort meetings by start time
        intervals = sorted(intervals)
        # Step 2: each meeting must start no earlier than the previous one ends
        for i in range(1, len(intervals)):
            if intervals[i][0] < intervals[i - 1][1]:
                return False
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.canAttendMeetings([]) is True                          # no meetings
    assert s.canAttendMeetings([[9, 10], [1, 3], [4, 6]]) is True   # unsorted, no clash
    assert s.canAttendMeetings([[1, 5], [4, 8]]) is False           # overlap
    assert s.canAttendMeetings([[1, 3], [3, 6]]) is True            # back-to-back is fine
    assert s.canAttendMeetings([[2, 4]]) is True                    # single meeting
    print("all tests passed")
