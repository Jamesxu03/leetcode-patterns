"""
Edit Distance | NeetCode 150 | 2-D Dynamic Programming | Medium | LeetCode #72
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i][j] = fewest edits to turn the first i chars of word1 into the first j chars of
word2. If the last chars match, no edit is needed (diagonal). Otherwise pay 1 for the
cheapest of: delete (up), insert (left) or replace (diagonal).
Time O(m * n), space O(m * n).
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        m, n = len(word1), len(word2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Step 1: borders: turning a prefix into "" takes i deletes; "" into a prefix takes j inserts
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if word1[i - 1] == word2[j - 1]:
                    # Step 2: last chars already equal: free, copy the diagonal
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # Step 3: pay 1 for the cheapest edit: delete (up), insert (left), replace (diagonal)
                    dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
        # Step 4: bottom-right cell = whole word1 into whole word2
        return dp[m][n]


if __name__ == "__main__":
    s = Solution()
    assert s.minDistance("cart", "arts") == 2   # delete c, insert s
    assert s.minDistance("", "abc") == 3        # three inserts
    assert s.minDistance("abc", "") == 3        # three deletes
    assert s.minDistance("same", "same") == 0
    assert s.minDistance("kit", "sit") == 1     # one replace
    assert s.minDistance("sunday", "saturday") == 3
    print("all tests passed")
