"""
Trapping Rain Water | NeetCode 150 | Two Pointers | Hard | LeetCode #42
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: water above a bar = min(tallest bar to its left, tallest bar to its right) - bar.
Walk two pointers inward, keeping left_max and right_max. Whichever side has the smaller
max is the limiting side, so that side's next bar can be settled right away.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def trap(self, height: List[int]) -> int:
        if not height:
            return 0
        # Step 1: pointers at both ends, each with the tallest bar seen on its side
        l, r = 0, len(height) - 1
        left_max, right_max = height[l], height[r]
        water = 0
        while l < r:
            # Step 2: the side with the smaller max is the bottleneck, so settle that side
            if left_max < right_max:
                # Step 3: step left inward, update its max, add water above this bar
                l += 1
                left_max = max(left_max, height[l])
                water += left_max - height[l]
            else:
                # Step 4: same on the right side
                r -= 1
                right_max = max(right_max, height[r])
                water += right_max - height[r]
        return water


if __name__ == "__main__":
    s = Solution()
    assert s.trap([3, 0, 1, 0, 2]) == 5
    assert s.trap([]) == 0                        # no bars
    assert s.trap([1, 2, 3, 4]) == 0              # rising: water runs off
    assert s.trap([5, 1, 5]) == 4                 # simple bowl
    assert s.trap([2, 0, 3, 0, 1, 0, 4]) == 10    # several pools
    print("all tests passed")
