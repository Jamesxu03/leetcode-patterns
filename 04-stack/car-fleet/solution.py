"""
Car Fleet | NeetCode 150 | Stack | Medium | LeetCode #853
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: sort cars from closest-to-target to farthest and compute each car's arrival
time if it drove alone. A car that would arrive no later than the fleet ahead of
it catches up and joins that fleet; a slower one starts a new fleet. The stack
holds one arrival time per fleet.
Time O(n log n) for the sort, space O(n).
"""
from typing import List


class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        # Step 1: pair each car's position with its speed, closest to target first
        cars = sorted(zip(position, speed), reverse=True)
        stack = []  # arrival time of each fleet's leader
        for p, s in cars:
            # Step 2: time this car needs if nothing blocks it
            time = (target - p) / s
            stack.append(time)
            # Step 3: if it would arrive no later than the fleet ahead, it merges into it
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        # Step 4: one stack entry per fleet
        return len(stack)


if __name__ == "__main__":
    s = Solution()
    assert s.carFleet(12, [10, 8, 0, 5], [2, 4, 2, 1]) == 2
    assert s.carFleet(10, [3], [2]) == 1                  # a single car
    assert s.carFleet(10, [0, 4, 2], [2, 1, 3]) == 1      # everyone catches the slow leader
    assert s.carFleet(10, [6, 8], [3, 2]) == 2            # the back car never catches up
    assert s.carFleet(20, [0, 5, 10], [1, 1, 1]) == 3     # same speed, never meet
    print("all tests passed")
