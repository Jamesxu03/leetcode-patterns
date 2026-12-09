"""
Regular Expression Matching | NeetCode 150 | 2-D Dynamic Programming | Hard | LeetCode #10
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i][j] = does the suffix s[i:] match the pattern suffix p[j:]? Fill from the end.
A plain char or '.' must match one char and move both pointers (diagonal). A 'x*' pair
either matches zero chars (skip the pair: two columns right) or eats one matching
char and stays on the same pair (one row down).
Time O(m * n), space O(m * n).
"""


class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        # Step 1: (m+1) x (n+1) table; empty string vs empty pattern is a match
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[m][n] = True
        # Step 2: fill from the bottom-right; i = m (empty s left) still matters for x* pairs
        for i in range(m, -1, -1):
            for j in range(n - 1, -1, -1):
                # Step 3: does the current pattern char match the current string char?
                first = i < m and p[j] in (s[i], ".")
                if j + 1 < n and p[j + 1] == "*":
                    # Step 4: star pair: use it zero times, or eat one char and stay on the pair
                    dp[i][j] = dp[i][j + 2] or (first and dp[i + 1][j])
                else:
                    # Step 5: plain char or '.': must match and both move on
                    dp[i][j] = first and dp[i + 1][j + 1]
        # Step 6: whole string vs whole pattern
        return dp[0][0]


if __name__ == "__main__":
    s = Solution()
    assert s.isMatch("xyy", "xy*") is True
    assert s.isMatch("xyy", "x.") is False       # '.' is exactly one char
    assert s.isMatch("", "a*b*") is True         # stars can match nothing
    assert s.isMatch("", "a") is False
    assert s.isMatch("abcd", ".*d") is True      # '.*' swallows any run
    assert s.isMatch("aaa", "ab*a*c*a") is True
    assert s.isMatch("ab", ".*c") is False
    print("all tests passed")
