"""
Gas Station | NeetCode 150 | Greedy | Medium | LeetCode #134
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: if total gas < total cost, no start works. Otherwise drive from station 0 keeping a
running tank. Whenever the tank goes negative at station i, no station from the current
start up to i can be the start either, so restart at i + 1 with an empty tank.
Time O(n), space O(1).
"""
from typing import List


class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        # Step 1: not enough gas overall means no answer
        if sum(gas) < sum(cost):
            return -1
        tank = 0
        start = 0
        for i in range(len(gas)):
            # Step 2: fill up at station i and pay to drive to i + 1
            tank += gas[i] - cost[i]
            # Step 3: ran dry: every start up to i fails, so try i + 1 with an empty tank
            if tank < 0:
                tank = 0
                start = i + 1
        # Step 4: total is enough, so the last surviving start is the answer
        return start


if __name__ == "__main__":
    s = Solution()
    assert s.canCompleteCircuit([1, 5, 2, 4], [3, 2, 4, 1]) == 1
    assert s.canCompleteCircuit([2, 2], [3, 2]) == -1     # total gas 4 < total cost 5
    assert s.canCompleteCircuit([4], [4]) == 0            # single station, exact fuel
    assert s.canCompleteCircuit([1, 1, 6], [2, 3, 1]) == 2  # answer is the last station
    assert s.canCompleteCircuit([3, 1, 1], [1, 2, 2]) == 0
    print("all tests passed")
