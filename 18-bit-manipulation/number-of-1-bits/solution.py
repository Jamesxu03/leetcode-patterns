"""
Number of 1 Bits | NeetCode 150 | Bit Manipulation | Easy | LeetCode #191
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: n & (n - 1) clears the lowest 1 bit of n. Keep doing it until n is 0 and count
how many times it took: the loop runs once per 1 bit, not once per bit position.
Time O(number of 1 bits), at most 32 steps. Space O(1).
"""


class Solution:
    def hammingWeight(self, n: int) -> int:
        # Step 1: start the count at zero
        count = 0
        while n:
            # Step 2: n - 1 flips the lowest 1 bit and everything below it, so the AND clears that bit
            n &= n - 1
            # Step 3: one 1 bit removed, count it
            count += 1
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.hammingWeight(0) == 0
    assert s.hammingWeight(1) == 1
    assert s.hammingWeight(12) == 2                 # 1100
    assert s.hammingWeight(0b1011011) == 5
    assert s.hammingWeight(2 ** 31) == 1            # only the top bit of 32
    assert s.hammingWeight(2 ** 32 - 1) == 32       # all 32 bits set
    print("all tests passed")
