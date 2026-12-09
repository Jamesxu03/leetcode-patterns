"""
Detect Squares | NeetCode 150 | Math & Geometry | Medium | LeetCode #2013
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: count how many times each point was added. For a query point, try every stored
point as the opposite (diagonal) corner: it must differ in x and y by the same
non-zero amount. The other two corners are then fixed, so multiply their counts.
Time O(1) per add, O(number of distinct points) per count. Space O(distinct points).
"""
from collections import Counter
from typing import List


class DetectSquares:

    def __init__(self):
        # Step 1: a counter of points (duplicates matter) plus a list of distinct points
        self.pt_count = Counter()
        self.pts = []

    def add(self, point: List[int]) -> None:
        p = (point[0], point[1])
        if self.pt_count[p] == 0:
            self.pts.append(p)
        self.pt_count[p] += 1

    def count(self, point: List[int]) -> int:
        qx, qy = point
        total = 0
        for x, y in self.pts:
            # Step 2: (x, y) can be the diagonal corner only if it forms a square, not a line
            if abs(qx - x) != abs(qy - y) or x == qx:
                continue
            # Step 3: the other two corners are fixed; multiply how many of each exist
            total += self.pt_count[(x, y)] * self.pt_count[(qx, y)] * self.pt_count[(x, qy)]
        return total


if __name__ == "__main__":
    ds = DetectSquares()
    ds.add([1, 1])
    ds.add([1, 4])
    ds.add([4, 1])
    assert ds.count([4, 4]) == 1      # one square of side 3
    assert ds.count([2, 2]) == 0      # no matching corners
    ds.add([1, 4])                    # duplicate corner
    assert ds.count([4, 4]) == 2      # two ways to pick the (1, 4) corner
    ds.add([7, 1])
    ds.add([7, 4])
    assert ds.count([4, 4]) == 2 + 1  # left square 1*1*2, plus right square via (7, 1)
    ds.add([4, 4])
    assert ds.count([4, 1]) == 2 + 1  # diagonal (1, 4) gives 2*1*1, diagonal (7, 4) gives 1*1*1

    ds2 = DetectSquares()
    ds2.add([0, 0])
    ds2.add([0, 2])
    ds2.add([2, 0])
    ds2.add([0, -2])
    ds2.add([2, -2])
    assert ds2.count([2, 2]) == 1     # square above the x axis
    assert ds2.count([5, 5]) == 0
    print("all tests passed")
