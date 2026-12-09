"""
Permutations | NeetCode 150 | Backtracking | Medium | LeetCode #46
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: fill the answer one slot at a time. For each slot, try every number that
is not already used on the current path, mark it used, fill the next slot, then
unmark it. When every slot is filled we have one ordering.
Time O(n * n!), space O(n) for the path and the used flags (plus the output).
"""
from typing import List


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # Step 1: answer list, the ordering being built, and which positions are used
        res = []
        perm = []
        used = [False] * len(nums)

        def dfs() -> None:
            # Step 2: base case - every slot is filled, record a copy
            if len(perm) == len(nums):
                res.append(perm.copy())
                return
            for i in range(len(nums)):
                # Step 3: only numbers not yet on this path can go in the next slot
                if used[i]:
                    continue
                # Step 4: choose nums[i], fill the remaining slots, then undo
                used[i] = True
                perm.append(nums[i])
                dfs()
                perm.pop()
                used[i] = False

        dfs()
        return res


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.permute([5, 6, 7])) == [
        [5, 6, 7], [5, 7, 6], [6, 5, 7], [6, 7, 5], [7, 5, 6], [7, 6, 5]
    ]
    assert s.permute([4]) == [[4]]                              # single number
    assert sorted(s.permute([0, -3])) == [[-3, 0], [0, -3]]     # negatives and zero
    assert len(s.permute([1, 2, 3, 4, 5])) == 120               # 5!
    assert len({tuple(p) for p in s.permute([9, 8, 7, 6])}) == 24  # all distinct
    print("all tests passed")
