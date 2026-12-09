"""
Kth Largest Element In a Stream | NeetCode 150 | Heap / Priority Queue | Easy | LeetCode #703
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep only the k largest values seen so far, in a MIN-heap of size k. The smallest
of those k values (the heap's top) is exactly the k-th largest overall. Each new value
is pushed, and if the heap grows past k the smallest is popped.
Time O(n log k) to build, O(log k) per add. Space O(k).
"""
import heapq
from typing import List


class KthLargest:
    def __init__(self, k: int, nums: List[int]):
        # Step 1: start a min-heap from the initial numbers
        self.k = k
        self.heap = list(nums)
        heapq.heapify(self.heap)
        # Step 2: throw away the smallest until only the k largest remain
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        # Step 3: add the new value, and drop the smallest if we now hold k + 1
        heapq.heappush(self.heap, val)
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)
        # Step 4: the smallest of the k largest is the k-th largest
        return self.heap[0]


if __name__ == "__main__":
    kl = KthLargest(2, [5, 1, 8])
    assert [kl.add(x) for x in [3, 9, 6, 10]] == [5, 8, 8, 9]

    one = KthLargest(1, [])                 # starts empty, k = 1 means "current max"
    assert [one.add(x) for x in [-1, 1, -2]] == [-1, 1, 1]

    three = KthLargest(3, [4, 4])           # duplicates count separately
    assert three.add(4) == 4
    assert three.add(2) == 4
    assert three.add(7) == 4                # heap holds 4, 4, 7
    assert three.add(9) == 4                # heap holds 4, 7, 9
    assert three.add(8) == 7                # heap holds 7, 8, 9
    print("all tests passed")
