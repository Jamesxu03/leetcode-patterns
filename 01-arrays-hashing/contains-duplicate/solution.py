"""
Contains Duplicate | NeetCode 150 | Arrays & Hashing | Easy | LeetCode #217
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: walk the list once and keep a set of the values already seen. The first value
that is already in the set is a repeat, so we can stop early and return True.
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        # Step 1: start with an empty set of values we've seen
        seen = set()
        for x in nums:
            # Step 2: if x is already in the set, we found a repeat
            if x in seen:
                return True
            # Step 3: otherwise remember x and keep going
            seen.add(x)
        # Step 4: we got through every value without a repeat
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.containsDuplicate([4, 9, 2, 9]) is True     # 9 appears twice
    assert s.containsDuplicate([6, 1, 3]) is False       # all different
    assert s.containsDuplicate([]) is False              # empty list
    assert s.containsDuplicate([7]) is False             # single value
    assert s.containsDuplicate([-1, 0, -1]) is True      # negatives
    print("all tests passed")
