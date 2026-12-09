"""
Subsets | NeetCode 150 | Backtracking | Medium | LeetCode #78
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: walk the list once, and at every index make a yes/no choice: put nums[i]
in the current subset, or leave it out. Each path of n choices is one subset,
so recording the subset at depth n lists all 2^n of them.
Time O(n * 2^n), space O(n) for the recursion (plus the output).
"""
from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # Step 1: the answer list and the subset being built on the current path
        res = []
        subset = []

        def dfs(i: int) -> None:
            # Step 2: base case - a choice was made for every element, so record a copy
            if i == len(nums):
                res.append(subset.copy())
                return
            # Step 3: choose - include nums[i] and decide the rest
            subset.append(nums[i])
            dfs(i + 1)
            # Step 4: un-choose - remove nums[i] and decide the rest without it
            subset.pop()
            dfs(i + 1)

        dfs(0)
        return res


def normalise(groups: List[List[int]]) -> List[List[int]]:
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    s = Solution()
    assert normalise(s.subsets([2, 9])) == [[], [2], [2, 9], [9]]
    assert normalise(s.subsets([7])) == [[], [7]]              # single element
    assert normalise(s.subsets([])) == [[]]                    # empty input: only the empty set
    assert len(s.subsets([4, -1, 6, 0])) == 16                 # 2^4 subsets
    assert normalise(s.subsets([5, 1, 3])) == [[], [1], [1, 3], [1, 3, 5], [1, 5], [3], [3, 5], [5]]
    print("all tests passed")
