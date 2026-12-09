"""
Multiply Strings | NeetCode 150 | Math & Geometry | Medium | LeetCode #43
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: grade-school multiplication. Digit i of num1 times digit j of num2 (counted
from the right) lands in slot i + j of the result, and anything over 9 carries into
slot i + j + 1. The product has at most len(num1) + len(num2) digits.
Time O(m * n), space O(m + n).
"""


class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        # Step 1: anything times zero is "0"
        if num1 == "0" or num2 == "0":
            return "0"
        # Step 2: a slot for every possible digit, stored lowest digit first
        res = [0] * (len(num1) + len(num2))
        a, b = num1[::-1], num2[::-1]
        # Step 3: multiply every digit pair and add it into slot i + j, carrying the overflow
        for i in range(len(a)):
            for j in range(len(b)):
                res[i + j] += int(a[i]) * int(b[j])
                res[i + j + 1] += res[i + j] // 10
                res[i + j] %= 10
        # Step 4: drop leading zeros (they sit at the end of the reversed list) and build the string
        while len(res) > 1 and res[-1] == 0:
            res.pop()
        return "".join(str(d) for d in reversed(res))


if __name__ == "__main__":
    s = Solution()
    assert s.multiply("12", "34") == "408"
    assert s.multiply("99", "99") == "9801"            # carries everywhere
    assert s.multiply("0", "4567") == "0"              # zero
    assert s.multiply("1", "1") == "1"
    assert s.multiply("123456789", "987654321") == str(123456789 * 987654321)
    assert s.multiply("5", "20") == "100"
    print("all tests passed")
