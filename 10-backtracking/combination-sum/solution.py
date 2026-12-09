"""
Combination Sum | NeetCode 150 | Backtracking | Medium | LeetCode #39
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: at index i, either use candidates[i] again (stay at i, so it can repeat)
or move past it for good (go to i + 1). Moving forward only means every
combination is built in one fixed order, so no duplicates appear.
Time O(2^(t/m)) roughly, where t = target and m = smallest candidate; space O(t/m) depth.
"""
from typing import List


class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        # Step 1: the answer list and the combination on the current path
        res = []
        cur = []

        def dfs(i: int, total: int) -> None:
            # Step 2: base cases - hit the target (record), or overshoot / run out (stop)
            if total == target:
                res.append(cur.copy())
                return
            if i >= len(candidates) or total > target:
                return
            # Step 3: use candidates[i] and stay at i, because it may be used again
            cur.append(candidates[i])
            dfs(i, total + candidates[i])
            # Step 4: undo it, then skip candidates[i] for the rest of this path
            cur.pop()
            dfs(i + 1, total)

        dfs(0, 0)
        return res


def normalise(groups: List[List[int]]) -> List[List[int]]:
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    s = Solution()
    assert normalise(s.combinationSum([2, 4], 6)) == [[2, 2, 2], [2, 4]]
    assert normalise(s.combinationSum([3, 5], 4)) == []                     # impossible
    assert normalise(s.combinationSum([7], 7)) == [[7]]                     # one number, used once
    assert normalise(s.combinationSum([3, 4, 5], 9)) == [[3, 3, 3], [4, 5]]
    assert normalise(s.combinationSum([1, 2], 3)) == [[1, 1, 1], [1, 2]]
    print("all tests passed")
