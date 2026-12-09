"""
Longest Consecutive Sequence | NeetCode 150 | Arrays & Hashing | Medium | LeetCode #128
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: put every number in a set. A number x starts a run only if x - 1 is NOT in the
set; from each such start, count x + 1, x + 2, ... while they're in the set. Every
number is counted in at most one run, so the whole thing is linear.
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Step 1: a set gives O(1) "is this number present?" checks (and drops duplicates)
        num_set = set(nums)
        longest = 0
        for x in num_set:
            # Step 2: only start counting at the beginning of a run
            if x - 1 not in num_set:
                # Step 3: extend the run upward while the next number exists
                length = 1
                while x + length in num_set:
                    length += 1
                # Step 4: keep the best run length
                longest = max(longest, length)
        return longest


if __name__ == "__main__":
    s = Solution()
    assert s.longestConsecutive([9, 2, 30, 4, 3, 5]) == 4    # 2, 3, 4, 5
    assert s.longestConsecutive([]) == 0                     # empty
    assert s.longestConsecutive([5, 5, 5]) == 1              # duplicates only
    assert s.longestConsecutive([-2, -1, 0, 7, 8]) == 3      # negatives
    assert s.longestConsecutive([9, 1, 6, 3]) == 1           # no neighbours at all
    print("all tests passed")
