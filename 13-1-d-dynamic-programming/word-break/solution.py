"""
Word Break | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #139
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: dp[i] is True if the first i letters can be split into dictionary words. The
prefix of length i works if some word w ends exactly at i and the part before it,
dp[i - len(w)], also works. dp[0] = True (the empty prefix).
Time O(n * m * L) for n letters, m words of length up to L; space O(n).
"""
from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Step 1: dp[i] = first i letters can be split; the empty prefix can
        dp = [True] + [False] * len(s)
        for i in range(1, len(s) + 1):
            # Step 2: prefix i works if some word ends at i and dp before that word is True
            for w in wordDict:
                start = i - len(w)
                if start >= 0 and dp[start] and s[start:i] == w:
                    dp[i] = True
                    break
        # Step 3: can the whole string be split?
        return dp[len(s)]


if __name__ == "__main__":
    s = Solution()
    assert s.wordBreak("catsdog", ["cat", "cats", "dog"]) is True      # cats + dog
    assert s.wordBreak("icecream", ["ice", "cream"]) is True
    assert s.wordBreak("icecreams", ["ice", "cream"]) is False         # leftover s
    assert s.wordBreak("aaaa", ["a", "aa"]) is True                    # words can repeat
    assert s.wordBreak("ab", ["a"]) is False
    assert s.wordBreak("carsandcats", ["car", "cars", "and", "sand", "cat", "cats"]) is True
    print("all tests passed")
