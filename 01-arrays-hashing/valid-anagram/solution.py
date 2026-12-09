"""
Valid Anagram | NeetCode 150 | Arrays & Hashing | Easy | LeetCode #242
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: two strings are anagrams exactly when every character appears the same number
of times in both. Count characters of s up, count characters of t down, and check
that every count ends at zero.
Time O(n), space O(1) (at most 26 lowercase letters in the counter).
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # Step 1: different lengths can never be anagrams
        if len(s) != len(t):
            return False
        # Step 2: count each character: +1 for s, -1 for t
        count = {}
        for a, b in zip(s, t):
            count[a] = count.get(a, 0) + 1
            count[b] = count.get(b, 0) - 1
        # Step 3: anagrams leave every count at exactly zero
        for c in count.values():
            if c != 0:
                return False
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isAnagram("listen", "silent") is True
    assert sol.isAnagram("dusty", "study") is True
    assert sol.isAnagram("aab", "abb") is False     # same letters, wrong counts
    assert sol.isAnagram("abc", "ab") is False      # different lengths
    assert sol.isAnagram("", "") is True            # two empty strings
    print("all tests passed")
