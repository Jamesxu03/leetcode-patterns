"""
Palindromic Substrings | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #647
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: same centre expansion as Longest Palindromic Substring, but count instead of
keeping the longest. Every successful expansion step is one more palindrome.
Time O(n^2), space O(1).
"""


class Solution:
    def countSubstrings(self, s: str) -> int:
        count = 0
        for center in range(len(s)):
            # Step 1: try both centre types: the letter itself and the gap after it
            for l, r in ((center, center), (center, center + 1)):
                # Step 2: each time the ends match we have found one more palindrome
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    count += 1
                    l -= 1
                    r += 1
        # Step 3: every palindrome has exactly one centre, so nothing is double counted
        return count


if __name__ == "__main__":
    s = Solution()
    assert s.countSubstrings("x") == 1
    assert s.countSubstrings("abc") == 3       # only single letters
    assert s.countSubstrings("aaa") == 6       # a, a, a, aa, aa, aaa
    assert s.countSubstrings("abba") == 6      # a, b, b, a, bb, abba
    assert s.countSubstrings("aba") == 4       # a, b, a, aba
    print("all tests passed")
