"""
Koko Eating Bananas | NeetCode 150 | Binary Search | Medium | LeetCode #875
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: binary search on the answer. A faster eating speed never needs more hours,
so "can she finish in h hours at speed k?" flips from no to yes exactly once as k
grows from 1 to max(piles). Find the first speed where it says yes.
Time O(n log m) where m = max(piles), space O(1).
"""
from typing import List


class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Step 1: the answer lies between 1 and the biggest pile
        l, r = 1, max(piles)
        res = r
        while l <= r:
            k = (l + r) // 2
            # Step 2: hours needed at speed k (each pile rounds up to whole hours)
            hours = sum((p + k - 1) // k for p in piles)
            # Step 3: fast enough -> remember it and try slower; too slow -> go faster
            if hours <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.minEatingSpeed([4, 9, 6], 5) == 5
    assert s.minEatingSpeed([10], 2) == 5          # one pile split over two hours
    assert s.minEatingSpeed([3, 3, 3], 3) == 3     # h equals the number of piles
    assert s.minEatingSpeed([1, 1, 1, 1], 4) == 1  # slowest speed is enough
    assert s.minEatingSpeed([8, 8], 3) == 8        # any slower needs 4 hours
    assert s.minEatingSpeed([7, 2], 100) == 1      # lots of spare time
    print("all tests passed")
