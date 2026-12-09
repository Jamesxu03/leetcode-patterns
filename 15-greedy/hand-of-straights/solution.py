"""
Hand of Straights | NeetCode 150 | Greedy | Medium | LeetCode #846
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the smallest card left must start a group, because nothing smaller exists to put
it after. So repeatedly take the smallest remaining value (min-heap of distinct values)
and use up first, first + 1, ..., first + groupSize - 1 from the counts.
Time O(n log n), space O(n).
"""
import heapq
from collections import Counter
from typing import List


class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        # Step 1: cards must split evenly into groups
        if len(hand) % groupSize:
            return False
        # Step 2: count each value and keep the distinct values in a min-heap
        count = Counter(hand)
        heap = list(count.keys())
        heapq.heapify(heap)
        while heap:
            # Step 3: the smallest remaining value has to start the next group
            first = heap[0]
            for v in range(first, first + groupSize):
                if count[v] == 0:
                    return False  # a needed card is missing
                # Step 4: use one card of value v
                count[v] -= 1
                if count[v] == 0:
                    # Step 5: a value that runs out must be the current minimum, or a gap is left behind
                    if v != heap[0]:
                        return False
                    heapq.heappop(heap)
        return True


if __name__ == "__main__":
    s = Solution()
    assert s.isNStraightHand([5, 3, 4, 6, 7, 5], 3) is True   # [3,4,5] and [5,6,7]
    assert s.isNStraightHand([1, 2, 4, 5], 2) is True         # [1,2] and [4,5]
    assert s.isNStraightHand([1, 2, 3, 4], 3) is False        # 4 cards can't make groups of 3
    assert s.isNStraightHand([2, 3, 5, 6], 2) is True
    assert s.isNStraightHand([1, 1, 2, 3], 2) is False        # [1,2] then [1,3] has a gap
    assert s.isNStraightHand([9], 1) is True                  # groups of 1 always work
    print("all tests passed")
