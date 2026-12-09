"""
Distinct Subsequences | NeetCode 150 | 2-D Dynamic Programming | Hard | LeetCode #115
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i][j] = number of ways to pick the first j chars of t, in order, out of the first
i chars of s. The i-th char of s is either skipped (dp[i-1][j]) or, if it equals the j-th
char of t, used to match it (dp[i-1][j-1]). Add both.
Time O(m * n), space O(m * n).
"""


class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        m, n = len(s), len(t)
        # Step 1: column 0: the empty t can be picked from any prefix of s in exactly one way
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(m + 1):
            dp[i][0] = 1
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                # Step 2: always allowed: skip s's i-th char (cell above)
                dp[i][j] = dp[i - 1][j]
                # Step 3: if the chars match, also count using it (diagonal cell)
                if s[i - 1] == t[j - 1]:
                    dp[i][j] += dp[i - 1][j - 1]
        # Step 4: all of s, all of t
        return dp[m][n]


if __name__ == "__main__":
    sol = Solution()
    assert sol.numDistinct("aabb", "ab") == 4     # 2 choices of a x 2 choices of b
    assert sol.numDistinct("abc", "") == 1        # empty t: pick nothing
    assert sol.numDistinct("", "a") == 0          # empty s can't supply anything
    assert sol.numDistinct("xyz", "zy") == 0      # order matters
    assert sol.numDistinct("cococ", "coc") == 4
    print("all tests passed")
