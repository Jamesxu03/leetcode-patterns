"""
Merge Triplets to Form Target Triplet | NeetCode 150 | Greedy | Medium | LeetCode #1899
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: merging takes the max per position, so a triplet with any value above the target
would poison that position forever: skip it. Every other triplet is safe to merge.
The answer is yes if the safe triplets, between them, hit the target exactly in all 3 positions.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def mergeTriplets(self, triplets: List[List[int]], target: List[int]) -> bool:
        # Step 1: which of the 3 positions have been matched exactly so far
        matched = set()
        for t in triplets:
            # Step 2: skip any triplet that overshoots the target anywhere
            if t[0] > target[0] or t[1] > target[1] or t[2] > target[2]:
                continue
            # Step 3: a safe triplet marks every position where it equals the target
            for i in range(3):
                if t[i] == target[i]:
                    matched.add(i)
        # Step 4: all three positions must be covered
        return len(matched) == 3


if __name__ == "__main__":
    s = Solution()
    assert s.mergeTriplets([[1, 4, 2], [3, 1, 6], [3, 2, 2]], [3, 4, 2]) is True   # merge 1st and 3rd
    assert s.mergeTriplets([[2, 5, 1], [1, 1, 1]], [2, 3, 1]) is False             # 5 overshoots
    assert s.mergeTriplets([[7, 7, 7]], [7, 7, 7]) is True                         # already equal
    assert s.mergeTriplets([[1, 2, 3], [1, 2, 2]], [1, 2, 4]) is False             # 4 never reached
    assert s.mergeTriplets([[1, 1, 1], [9, 9, 9]], [1, 1, 1]) is True              # ignore the big one
    print("all tests passed")
