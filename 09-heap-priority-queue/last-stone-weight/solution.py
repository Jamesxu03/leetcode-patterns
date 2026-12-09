"""
Last Stone Weight | NeetCode 150 | Heap / Priority Queue | Easy | LeetCode #1046
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: every round needs the two heaviest stones, which is exactly what a max-heap
gives in O(log n). Python's heapq is a min-heap, so store negated weights.
Smash the top two, push back the difference if it isn't zero, repeat.
Time O(n log n), space O(n).
"""
import heapq
from typing import List


class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Step 1: build a max-heap by negating the weights
        heap = [-s for s in stones]
        heapq.heapify(heap)
        while len(heap) > 1:
            # Step 2: take the two heaviest stones
            first = -heapq.heappop(heap)
            second = -heapq.heappop(heap)
            # Step 3: if they differ, the leftover piece goes back in
            if first != second:
                heapq.heappush(heap, -(first - second))
        # Step 4: one stone left, or none
        return -heap[0] if heap else 0


if __name__ == "__main__":
    s = Solution()
    assert s.lastStoneWeight([6, 3, 9, 2]) == 2
    assert s.lastStoneWeight([10, 1, 1, 1]) == 7   # the big stone gets chipped three times
    assert s.lastStoneWeight([4, 4]) == 0          # equal stones destroy each other
    assert s.lastStoneWeight([5]) == 5             # nothing to smash
    assert s.lastStoneWeight([3, 5, 3, 5]) == 0    # pairs cancel out
    print("all tests passed")
