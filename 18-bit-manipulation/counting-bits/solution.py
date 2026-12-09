"""
Counting Bits | NeetCode 150 | Bit Manipulation | Easy | LeetCode #338
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dynamic programming on the binary form. i >> 1 is i with its last bit chopped
off, and it is smaller than i, so its count is already known. Add back the chopped
bit: bits[i] = bits[i >> 1] + (i & 1).
Time O(n), space O(1) extra (the output list aside).
"""
from typing import List


class Solution:
    def countBits(self, n: int) -> List[int]:
        # Step 1: answers for 0..n, with bits[0] = 0
        bits = [0] * (n + 1)
        for i in range(1, n + 1):
            # Step 2: reuse the count of i without its last bit, then add that last bit back
            bits[i] = bits[i >> 1] + (i & 1)
        return bits


if __name__ == "__main__":
    s = Solution()
    assert s.countBits(0) == [0]
    assert s.countBits(1) == [0, 1]
    assert s.countBits(6) == [0, 1, 1, 2, 1, 2, 2]
    assert s.countBits(8) == [0, 1, 1, 2, 1, 2, 2, 3, 1]
    assert s.countBits(1000) == [bin(i).count("1") for i in range(1001)]
    print("all tests passed")
