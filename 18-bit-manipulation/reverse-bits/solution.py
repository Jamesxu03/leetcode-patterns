"""
Reverse Bits | NeetCode 150 | Bit Manipulation | Easy | LeetCode #190
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: treat n as exactly 32 bits. 32 times: shift the answer left to make room, copy
n's lowest bit into it, then shift n right. The bit that left n first ends up highest.
Time O(32) = O(1), space O(1).
"""


class Solution:
    def reverseBits(self, n: int) -> int:
        # Step 1: start with an empty answer
        res = 0
        # Step 2: always 32 rounds, so leading zeros of n become trailing zeros of res
        for _ in range(32):
            # Step 3: make room in res and drop n's lowest bit into it
            res = (res << 1) | (n & 1)
            # Step 4: move on to n's next bit
            n >>= 1
        return res


if __name__ == "__main__":
    s = Solution()
    assert s.reverseBits(0) == 0
    assert s.reverseBits(1) == 2 ** 31                       # lowest bit -> highest bit
    assert s.reverseBits(2 ** 31) == 1
    assert s.reverseBits(0b1011) == 0b1101 << 28             # 0...01011 -> 11010...0
    assert s.reverseBits(2 ** 32 - 1) == 2 ** 32 - 1         # all ones stay all ones
    x = 0b00000010100101000001111010011100
    assert s.reverseBits(s.reverseBits(x)) == x              # reversing twice gives it back
    print("all tests passed")
