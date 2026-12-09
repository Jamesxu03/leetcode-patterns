"""
Minimum Interval to Include Each Query | NeetCode 150 | Intervals | Hard | LeetCode #1851
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: answer the queries in increasing order. Sort intervals by left end; as the query
grows, push every interval that has started into a min-heap keyed by size, and lazily pop
intervals from the top that have already ended. The top of the heap is then the smallest
interval containing the query.
Time O(n log n + q log q), space O(n + q).
"""
import heapq
from typing import List


class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals = sorted(intervals)
        heap = []      # (size, right end)
        answer = {}
        i = 0
        # Step 1: handle the queries from smallest to largest
        for q in sorted(set(queries)):
            # Step 2: push every interval that starts at or before q, keyed by its size
            while i < len(intervals) and intervals[i][0] <= q:
                left, right = intervals[i]
                heapq.heappush(heap, (right - left + 1, right))
                i += 1
            # Step 3: drop intervals from the top that end before q
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            # Step 4: the smallest remaining interval contains q
            answer[q] = heap[0][0] if heap else -1
        # Step 5: report the answers in the original query order
        return [answer[q] for q in queries]


if __name__ == "__main__":
    s = Solution()
    assert s.minInterval([[1, 3], [2, 8], [5, 6], [9, 9]], [2, 5, 7, 9, 10]) == [3, 2, 7, 1, -1]
    assert s.minInterval([[4, 4]], [4, 3]) == [1, -1]                  # exact point, then miss
    assert s.minInterval([[1, 10], [3, 4]], [3, 1]) == [2, 10]         # queries out of order
    assert s.minInterval([[1, 5]], [2, 2]) == [5, 5]                   # repeated query
    assert s.minInterval([[5, 6]], [1]) == [-1]                        # before every interval
    print("all tests passed")
