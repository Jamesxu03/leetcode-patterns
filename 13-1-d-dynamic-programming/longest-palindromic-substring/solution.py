"""
Longest Palindromic Substring | NeetCode 150 | 1-D Dynamic Programming | Medium | LeetCode #5
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: every palindrome grows outward from a centre, which is either one letter (odd
length) or the gap between two letters (even length). Try all 2n - 1 centres and expand
while the two ends match; keep the longest one found.
Time O(n^2), space O(1).
"""


class Solution:
    def longestPalindrome(self, s: str) -> str:
        best_l, best_r = 0, 0  # inclusive bounds of the best palindrome so far
        for center in range(len(s)):
            # Step 1: try both centre types: the letter itself and the gap after it
            for l, r in ((center, center), (center, center + 1)):
                # Step 2: expand while both ends are inside and match
                while l >= 0 and r < len(s) and s[l] == s[r]:
                    l -= 1
                    r += 1
                # Step 3: the palindrome is s[l + 1 .. r - 1]; keep it if longest
                if (r - 1) - (l + 1) > best_r - best_l:
                    best_l, best_r = l + 1, r - 1
        return s[best_l:best_r + 1]


if __name__ == "__main__":
    s = Solution()
    assert s.longestPalindrome("a") == "a"
    assert s.longestPalindrome("xabay") == "aba"           # odd centre
    assert s.longestPalindrome("zbbq") == "bb"             # even centre
    assert s.longestPalindrome("racecar") == "racecar"     # whole string
    assert s.longestPalindrome("abcd") == "a"              # no repeats: first letter
    assert s.longestPalindrome("banana") == "anana"
    print("all tests passed")
