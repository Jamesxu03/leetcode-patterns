"""
Interleaving String | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #97
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i][j] = can the first i + j chars of s3 be built from the first i chars of s1
and the first j chars of s2? The last char used came either from s1 (look up) or from
s2 (look left), and it has to equal s3[i + j - 1].
Time O(m * n), space O(m * n).
"""


class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        m, n = len(s1), len(s2)
        # Step 1: lengths must add up, otherwise no interleaving can exist
        if m + n != len(s3):
            return False
        # Step 2: dp[0][0] is True: two empty prefixes build the empty prefix of s3
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True
        for i in range(m + 1):
            for j in range(n + 1):
                k = i + j - 1  # index in s3 of the char this cell must place
                # Step 3: last char taken from s1 (come from the cell above)
                if i > 0 and dp[i - 1][j] and s1[i - 1] == s3[k]:
                    dp[i][j] = True
                # Step 4: last char taken from s2 (come from the cell on the left)
                if j > 0 and dp[i][j - 1] and s2[j - 1] == s3[k]:
                    dp[i][j] = True
        # Step 5: both strings fully used
        return dp[m][n]


if __name__ == "__main__":
    s = Solution()
    assert s.isInterleave("ab", "cd", "acbd") is True
    assert s.isInterleave("ab", "cd", "adbc") is False   # s2's order broken
    assert s.isInterleave("", "", "") is True            # all empty
    assert s.isInterleave("abc", "", "abc") is True      # one side empty
    assert s.isInterleave("a", "b", "abc") is False      # length mismatch
    assert s.isInterleave("aab", "axy", "aaxaby") is True  # both start with 'a': greedy picking fails
    print("all tests passed")
