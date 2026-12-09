"""
Jump Game | NeetCode 150 | Greedy | Medium | LeetCode #55
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: work backwards with a "goal" index that we know can reach the end. Start with the
goal at the last index. Any earlier index i with i + nums[i] >= goal can reach the goal,
so it becomes the new goal. If the goal slides all the way to 0, the start works.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # Step 1: the last index trivially reaches itself
        goal = len(nums) - 1
        # Step 2: scan right to left
        for i in range(len(nums) - 2, -1, -1):
            # Step 3: if i can jump to (or past) the goal, i becomes the new goal
            if i + nums[i] >= goal:
                goal = i
        # Step 4: success if the goal has moved back to the start
        return goal == 0


if __name__ == "__main__":
    s = Solution()
    assert s.canJump([1, 2, 0, 1, 0]) is True    # 0 -> 1 -> 3 -> 4
    assert s.canJump([2, 0, 1, 0, 4]) is False   # stuck on the 0 at index 3
    assert s.canJump([0]) is True                # already at the end
    assert s.canJump([0, 1]) is False            # can't leave the start
    assert s.canJump([4, 0, 0, 0, 0]) is True    # one big jump
    print("all tests passed")
