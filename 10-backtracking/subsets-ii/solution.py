"""
Subsets II | NeetCode 150 | Backtracking | Medium | LeetCode #90
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: same include/skip tree as Subsets, but sort first. When we decide to skip
a value, skip every copy of it too; otherwise "skip the first 5, take the
second 5" would rebuild a subset we already made.
Time O(n * 2^n), space O(n) for the recursion (plus the output).
"""
from typing import List


class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # Step 1: sort so equal values are next to each other
        nums.sort()
        res = []
        subset = []

        def dfs(i: int) -> None:
            # Step 2: base case - every position decided, record a copy
            if i == len(nums):
                res.append(subset.copy())
                return
            # Step 3: include nums[i] and decide the rest
            subset.append(nums[i])
            dfs(i + 1)
            subset.pop()
            # Step 4: exclude nums[i] AND all its copies, then decide the rest
            while i + 1 < len(nums) and nums[i] == nums[i + 1]:
                i += 1
            dfs(i + 1)

        dfs(0)
        return res


def normalise(groups: List[List[int]]) -> List[List[int]]:
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    s = Solution()
    assert normalise(s.subsetsWithDup([5, 2, 5])) == [[], [2], [2, 5], [2, 5, 5], [5], [5, 5]]
    assert normalise(s.subsetsWithDup([3, 3, 3])) == [[], [3], [3, 3], [3, 3, 3]]   # all equal
    assert normalise(s.subsetsWithDup([8])) == [[], [8]]
    assert normalise(s.subsetsWithDup([1, 4])) == [[], [1], [1, 4], [4]]           # no duplicates
    assert len(s.subsetsWithDup([0, 1, 1, 2])) == 12                               # 2 * 3 * 2
    print("all tests passed")
