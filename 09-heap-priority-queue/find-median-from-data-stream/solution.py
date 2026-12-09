"""
Find Median From Data Stream | NeetCode 150 | Heap / Priority Queue | Hard | LeetCode #295
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: split the numbers into a lower half and an upper half. The lower half is a
MAX-heap (its top is the biggest small number), the upper half a MIN-heap (its top is
the smallest big number). Keep the halves equal in size, or the lower one bigger by 1;
then the median is one top, or the average of the two tops.
Time O(log n) per addNum, O(1) per findMedian. Space O(n).
"""
import heapq
from typing import List


class MedianFinder:
    def __init__(self):
        # Step 1: two heaps; small holds the lower half (negated = max-heap), large the upper half
        self.small: List[int] = []
        self.large: List[int] = []

    def addNum(self, num: int) -> None:
        # Step 2: push into the lower half, then move its largest across to the upper half,
        # so every number in small stays <= every number in large
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))
        # Step 3: rebalance so small has the same size as large, or exactly one more
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        # Step 4: odd count, the middle is the top of small; even count, average the two tops
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    medians = []
    for x in [5, 15, 1, 3]:
        mf.addNum(x)
        medians.append(mf.findMedian())
    assert medians == [5.0, 10.0, 5.0, 4.0]

    one = MedianFinder()
    one.addNum(-7)
    assert one.findMedian() == -7.0                   # single value

    neg = MedianFinder()
    for x in [-1, -2, -3, -4]:
        neg.addNum(x)
    assert neg.findMedian() == -2.5                   # negatives, even count

    same = MedianFinder()
    for x in [2, 2, 2]:
        same.addNum(x)
    assert same.findMedian() == 2.0                   # duplicates

    sorted_in = MedianFinder()
    for x in range(1, 8):                             # 1..7 arriving in order
        sorted_in.addNum(x)
    assert sorted_in.findMedian() == 4.0
    print("all tests passed")
