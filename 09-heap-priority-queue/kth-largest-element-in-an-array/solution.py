"""
Kth Largest Element In An Array | NeetCode 150 | Heap / Priority Queue | Medium | LeetCode #215
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: scan the numbers while keeping the k largest seen so far in a MIN-heap of size k.
Whenever it grows to k + 1, pop the smallest. At the end the heap's top (the smallest
of the k largest) is the k-th largest. No full sort needed.
Time O(n log k), space O(k). (Quickselect is O(n) on average; see README.)
"""
import heapq
from typing import List


class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Step 1: a min-heap that will hold the k largest values seen so far
        heap: List[int] = []
        for x in nums:
            # Step 2: add every number
            heapq.heappush(heap, x)
            # Step 3: too many, so drop the smallest (it can't be in the top k)
            if len(heap) > k:
                heapq.heappop(heap)
        # Step 4: the smallest of the top k is the k-th largest
        return heap[0]


if __name__ == "__main__":
    s = Solution()
    assert s.findKthLargest([7, 2, 9, 4, 9, 1], 3) == 7   # sorted desc: 9, 9, 7, ...
    assert s.findKthLargest([7, 2, 9, 4, 9, 1], 1) == 9   # k = 1 is the max
    assert s.findKthLargest([7, 2, 9, 4, 9, 1], 6) == 1   # k = n is the min
    assert s.findKthLargest([5, 5, 5], 2) == 5            # all equal
    assert s.findKthLargest([-8, -3, -10, 0], 2) == -3    # negatives
    assert s.findKthLargest([42], 1) == 42
    print("all tests passed")
