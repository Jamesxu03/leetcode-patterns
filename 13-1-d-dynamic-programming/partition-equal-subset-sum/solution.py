"""
Partition Equal Subset Sum | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #416
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: two equal halves means some subset sums to total / 2. Keep a boolean array
reachable[s] = "some subset of the numbers seen so far adds up to s" and add the numbers
one at a time (0/1 knapsack). Loop s downwards so each number is used at most once.
Time O(n * total), space O(total).
"""
from typing import List


class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        # Step 1: an odd total can't be split into two equal halves
        if total % 2:
            return False
        target = total // 2
        # Step 2: reachable[s] = some subset sums to s; the empty subset gives 0
        reachable = [True] + [False] * target
        for x in nums:
            # Step 3: add x to every reachable sum, going right to left so x is used once
            for s in range(target, x - 1, -1):
                if reachable[s - x]:
                    reachable[s] = True
        # Step 4: can we hit exactly half?
        return reachable[target]


if __name__ == "__main__":
    s = Solution()
    assert s.canPartition([3, 1, 4, 2]) is True       # 3 + 2 = 1 + 4
    assert s.canPartition([1, 2, 4]) is False         # odd total
    assert s.canPartition([2, 2]) is True
    assert s.canPartition([1, 5]) is False            # even total, still impossible
    assert s.canPartition([6, 1, 2, 3]) is True       # 6 = 1 + 2 + 3
    assert s.canPartition([1]) is False
    print("all tests passed")
