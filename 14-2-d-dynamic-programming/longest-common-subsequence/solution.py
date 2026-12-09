"""
Longest Common Subsequence | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #1143
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i][j] = LCS length of the first i chars of text1 and the first j chars of text2.
If the last chars match, extend the diagonal (1 + dp[i-1][j-1]); otherwise drop one
char from either string and keep the better result (max of top and left).
Time O(m * n), space O(m * n).
"""


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m, n = len(text1), len(text2)
        # Step 1: (m+1) x (n+1) table; row 0 and column 0 mean "empty prefix", so LCS = 0
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Step 2: fill row by row, comparing the last char of each prefix
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    # Step 3: chars match, so take the diagonal and add 1
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    # Step 4: no match, so skip a char from one string: best of top and left
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        # Step 5: the bottom-right cell covers both full strings
        return dp[m][n]


if __name__ == "__main__":
    s = Solution()
    assert s.longestCommonSubsequence("acbd", "abcd") == 3     # "abd" or "acd"
    assert s.longestCommonSubsequence("stone", "longest") == 3  # "one"
    assert s.longestCommonSubsequence("xyz", "abc") == 0        # nothing in common
    assert s.longestCommonSubsequence("same", "same") == 4      # identical strings
    assert s.longestCommonSubsequence("a", "a") == 1
    print("all tests passed")
