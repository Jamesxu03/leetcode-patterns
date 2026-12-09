"""
Daily Temperatures | NeetCode 150 | Stack | Medium | LeetCode #739
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep a stack of days still waiting for a warmer day; their temperatures are
decreasing from bottom to top. A new, warmer day pops every cooler day off the top
and answers them all (distance = today - that day).
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # Step 1: default answer 0 (no warmer day), and a stack of waiting day indices
        res = [0] * len(temperatures)
        stack = []
        for i, t in enumerate(temperatures):
            # Step 2: today is the answer for every cooler day waiting on top
            while stack and temperatures[stack[-1]] < t:
                j = stack.pop()
                res[j] = i - j
            # Step 3: today now waits for its own warmer day
            stack.append(i)
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.dailyTemperatures([70, 68, 72, 71, 75]) == [2, 1, 2, 1, 0]
    assert s.dailyTemperatures([50, 50, 50]) == [0, 0, 0]      # equal is not warmer
    assert s.dailyTemperatures([80, 70, 60]) == [0, 0, 0]      # only getting colder
    assert s.dailyTemperatures([60, 70, 80]) == [1, 1, 0]      # warmer every day
    assert s.dailyTemperatures([30]) == [0]                    # a single day
    print("all tests passed")
