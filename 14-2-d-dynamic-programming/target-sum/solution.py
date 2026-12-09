"""
Target Sum | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #494
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the state is (how many numbers used, running sum). Keep a map running sum -> number
of sign choices that reach it. Each new number x moves every sum s to s + x and s - x,
carrying its count along. Many sign choices collapse into the same sum, which is the saving.
Time O(n * S) where S = sum(nums), space O(S).
"""
from collections import defaultdict
from typing import List


class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        # Step 1: before any number, the only reachable sum is 0, in exactly one way
        ways = {0: 1}
        for x in nums:
            # Step 2: each reachable sum branches into sum + x and sum - x
            nxt = defaultdict(int)
            for total, count in ways.items():
                nxt[total + x] += count
                nxt[total - x] += count
            # Step 3: this row of the table becomes the base for the next number
            ways = nxt
        # Step 4: read the count for the target (0 if it was never reached)
        return ways.get(target, 0)


if __name__ == "__main__":
    s = Solution()
    assert s.findTargetSumWays([1, 2, 1], 2) == 2   # +1+2-1 and -1+2+1
    assert s.findTargetSumWays([4], -4) == 1        # single number, minus sign
    assert s.findTargetSumWays([3], 2) == 0         # unreachable
    assert s.findTargetSumWays([0, 0], 0) == 4      # +0 and -0 count as different choices
    assert s.findTargetSumWays([2, 2, 2], 2) == 3   # pick which one gets the minus
    print("all tests passed")
