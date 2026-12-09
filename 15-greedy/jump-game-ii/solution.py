"""
Jump Game II | NeetCode 150 | Greedy | Medium | LeetCode #45
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: treat it like BFS over levels without a queue. The window [l, r] is every index
reachable with the current number of jumps. The next window runs from r + 1 to the
farthest index any position in the current window can reach. Count windows until r
covers the last index.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def jump(self, nums: List[int]) -> int:
        # Step 1: with 0 jumps we can only be at index 0
        jumps = 0
        l = r = 0
        # Step 2: keep expanding until the window contains the last index
        while r < len(nums) - 1:
            # Step 3: farthest index reachable from anywhere in the current window
            farthest = 0
            for i in range(l, r + 1):
                farthest = max(farthest, i + nums[i])
            # Step 4: the next window is everything newly reachable with one more jump
            l, r = r + 1, farthest
            jumps += 1
        return jumps


if __name__ == "__main__":
    s = Solution()
    assert s.jump([2, 1, 3, 1, 1, 2]) == 2   # 0 -> 2 -> 5
    assert s.jump([5]) == 0                  # already at the end
    assert s.jump([1, 1, 1, 1]) == 3         # one step at a time
    assert s.jump([4, 1, 1, 1, 1]) == 1      # one jump covers everything
    assert s.jump([1, 4, 1, 1, 1, 1]) == 2
    print("all tests passed")
