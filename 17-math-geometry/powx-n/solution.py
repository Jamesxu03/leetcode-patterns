"""
Pow(x, n) | NeetCode 150 | Math & Geometry | Medium | LeetCode #50
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: fast exponentiation by squaring. Read n in binary: each step squares the base,
and whenever the lowest bit of n is 1 we multiply that base into the answer. A
negative n just means 1 / x^|n|.
Time O(log n), space O(1).
"""


class Solution:
    def myPow(self, x: float, n: int) -> float:
        # Step 1: handle a negative exponent by flipping the base
        if n < 0:
            x, n = 1 / x, -n
        result = 1.0
        # Step 2: look at the bits of n from lowest to highest
        while n > 0:
            # Step 3: if this bit is 1, this power of x belongs in the answer
            if n & 1:
                result *= x
            # Step 4: square the base for the next bit and drop the bit we used
            x *= x
            n >>= 1
        return result


if __name__ == "__main__":
    s = Solution()
    assert abs(s.myPow(3.0, 5) - 243.0) < 1e-9
    assert abs(s.myPow(2.0, 10) - 1024.0) < 1e-9
    assert abs(s.myPow(2.0, -3) - 0.125) < 1e-9          # negative exponent
    assert s.myPow(7.5, 0) == 1.0                        # anything to the 0 is 1
    assert abs(s.myPow(-2.0, 3) - (-8.0)) < 1e-9         # negative base, odd power
    assert abs(s.myPow(1.0001, 100000) - 1.0001 ** 100000) < 1e-6
    assert s.myPow(1.0, -(2 ** 31)) == 1.0               # most negative 32-bit n
    print("all tests passed")
