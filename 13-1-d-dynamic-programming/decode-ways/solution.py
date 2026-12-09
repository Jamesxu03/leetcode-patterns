"""
Decode Ways | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #91
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: let dp(i) be the number of ways to decode the first i digits. The last piece is
either one digit (valid if it is not 0) or two digits (valid if 10..26), so
dp(i) = dp(i - 1) [if one digit works] + dp(i - 2) [if two digits work], dp(0) = 1.
Time O(n), space O(1).
"""


class Solution:
    def numDecodings(self, s: str) -> int:
        # Step 1: dp(0) = 1 (empty prefix); prev2 = dp(i - 2), prev1 = dp(i - 1)
        prev2, prev1 = 0, 1
        for i in range(1, len(s) + 1):
            cur = 0
            # Step 2: last digit on its own (a lone 0 is not a letter)
            if s[i - 1] != "0":
                cur += prev1
            # Step 3: last two digits together, if they make 10..26
            if i >= 2 and 10 <= int(s[i - 2:i]) <= 26:
                cur += prev2
            prev2, prev1 = prev1, cur
        return prev1


if __name__ == "__main__":
    s = Solution()
    assert s.numDecodings("7") == 1
    assert s.numDecodings("0") == 0          # leading zero
    assert s.numDecodings("123") == 3        # 1 2 3, 12 3, 1 23
    assert s.numDecodings("1227") == 3       # 27 is too big
    assert s.numDecodings("2101") == 1       # only 2 10 1
    assert s.numDecodings("30") == 0         # 30 is too big and 0 alone is invalid
    print("all tests passed")
