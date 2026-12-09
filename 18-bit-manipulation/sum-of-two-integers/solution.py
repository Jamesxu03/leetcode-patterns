"""
Sum of Two Integers | NeetCode 150 | Bit Manipulation | Medium | LeetCode #371
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a ^ b adds the bits without carrying, and (a & b) << 1 is exactly the carry.
Repeat with those two until the carry is 0. Python ints never overflow, so keep
everything inside 32 bits with a mask and turn the result back into a signed number.
Time O(32) = O(1), space O(1).
"""


class Solution:
    def getSum(self, a: int, b: int) -> int:
        # Step 1: a 32-bit mask, and the largest positive 32-bit value
        MASK = 0xFFFFFFFF
        MAX_INT = 0x7FFFFFFF
        a, b = a & MASK, b & MASK
        while b != 0:
            # Step 2: sum without carry, and the carry shifted to the next column, both kept to 32 bits
            a, b = (a ^ b) & MASK, ((a & b) << 1) & MASK
        # Step 3: if the 32-bit sign bit is set, convert back to a negative Python int
        return a if a <= MAX_INT else ~(a ^ MASK)


if __name__ == "__main__":
    s = Solution()
    assert s.getSum(3, 5) == 8
    assert s.getSum(0, 0) == 0
    assert s.getSum(-4, 9) == 5          # negative + positive
    assert s.getSum(6, -10) == -4        # result negative
    assert s.getSum(-7, -8) == -15       # both negative
    assert s.getSum(-1, 1) == 0          # carry runs through all 32 bits
    assert s.getSum(1000, -1000) == 0
    print("all tests passed")
