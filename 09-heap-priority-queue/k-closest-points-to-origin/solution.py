"""
K Closest Points to Origin | NeetCode 150 | Heap / Priority Queue | Medium | LeetCode #973
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep the k closest points seen so far in a MAX-heap keyed by distance, so the
farthest of them sits on top and can be thrown out when a closer point arrives.
Compare squared distances (x*x + y*y); the square root never changes the order.
Time O(n log k), space O(k).
"""
import heapq
from typing import List


class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap: List[tuple] = []  # entries are (-squared distance, x, y): a max-heap by distance
        for x, y in points:
            # Step 1: squared distance is enough to compare points
            dist = x * x + y * y
            # Step 2: push the point, negated so the farthest is on top
            heapq.heappush(heap, (-dist, x, y))
            # Step 3: more than k points kept, so drop the farthest one
            if len(heap) > k:
                heapq.heappop(heap)
        # Step 4: what's left are the k closest (in any order)
        return [[x, y] for _, x, y in heap]


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.kClosest([[2, 2], [-1, 3], [0, -1], [4, 0]], 2)) == [[0, -1], [2, 2]]
    assert sorted(s.kClosest([[5, 5], [-2, -2], [1, -1]], 1)) == [[1, -1]]
    assert sorted(s.kClosest([[1, 0], [0, 1], [3, 3]], 2)) == [[0, 1], [1, 0]]   # tie in distance, both kept
    assert sorted(s.kClosest([[7, -7], [0, 0]], 2)) == [[0, 0], [7, -7]]         # k = n returns everything
    assert s.kClosest([[-4, 6]], 1) == [[-4, 6]]                                  # single point
    print("all tests passed")
