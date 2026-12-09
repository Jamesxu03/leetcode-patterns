"""
Combination Sum II | NeetCode 150 | Backtracking | Medium | LeetCode #40
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: sort first. Each recursion level picks the next number from position
`start` onward; if a value equals the one just tried at the same level, skip it
(it would build the same combination again). Sorted order also lets us stop early.
Time O(n * 2^n), space O(n) for the recursion (plus the output).
"""
from typing import List


class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Step 1: sort so equal values sit together and we can stop once numbers get too big
        candidates.sort()
        res = []
        cur = []

        def dfs(start: int, total: int) -> None:
            # Step 2: base case - the path adds up to the target
            if total == target:
                res.append(cur.copy())
                return
            for j in range(start, len(candidates)):
                # Step 3: skip a value already tried at this same level (duplicate branch)
                if j > start and candidates[j] == candidates[j - 1]:
                    continue
                # Step 4: prune - sorted, so every later number overshoots too
                if total + candidates[j] > target:
                    break
                # Step 5: choose candidates[j], recurse from j + 1 (each item used once), undo
                cur.append(candidates[j])
                dfs(j + 1, total + candidates[j])
                cur.pop()

        dfs(0, 0)
        return res


def normalise(groups: List[List[int]]) -> List[List[int]]:
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    s = Solution()
    assert normalise(s.combinationSum2([3, 1, 2, 1], 4)) == [[1, 1, 2], [1, 3]]
    assert normalise(s.combinationSum2([2, 2, 2], 4)) == [[2, 2]]          # no repeated [2, 2]
    assert normalise(s.combinationSum2([5, 6], 3)) == []                    # every number too big
    assert normalise(s.combinationSum2([4], 4)) == [[4]]
    assert normalise(s.combinationSum2([1, 1, 1, 3, 3], 4)) == [[1, 3]]    # [1, 3] only once
    assert normalise(s.combinationSum2([1, 1, 1, 3, 3], 5)) == [[1, 1, 3]]
    print("all tests passed")
