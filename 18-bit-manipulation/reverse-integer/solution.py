"""
Reverse Integer | NeetCode 150 | Bit Manipulation | Medium | LeetCode #7
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: pop digits off the end of |x| with % 10 and push them onto the answer with
* 10. Before each push, check that the answer cannot pass the 32-bit limit, so we
never need a number bigger than 32 bits. Put the sign back at the end.
Time O(number of digits) = O(1), space O(1).
"""


class Solution:
    def reverse(self, x: int) -> int:
        # Step 1: remember the sign, work with the absolute value
        sign = -1 if x < 0 else 1
        x = abs(x)
        # the limit is 2^31 - 1 for positive answers and 2^31 for negative ones
        limit = 2 ** 31 - 1 if sign == 1 else 2 ** 31
        res = 0
        while x:
            # Step 2: pop the last digit
            x, digit = divmod(x, 10)
            # Step 3: res * 10 + digit must stay within the limit; check before pushing
            if res > (limit - digit) // 10:
                return 0
            # Step 4: push the digit onto the answer
            res = res * 10 + digit
        # Step 5: put the sign back
        return sign * res


if __name__ == "__main__":
    s = Solution()
    assert s.reverse(456) == 654
    assert s.reverse(-910) == -19                 # trailing zero disappears
    assert s.reverse(0) == 0
    assert s.reverse(7) == 7
    assert s.reverse(1999999999) == 0             # 9999999991 is too big
    assert s.reverse(-2147483412) == -2143847412  # close to the limit but fits
    assert s.reverse(-2147483648) == 0            # 8463847412 is too big
    assert s.reverse(1463847412) == 2147483641    # fits exactly under 2^31 - 1
    print("all tests passed")
