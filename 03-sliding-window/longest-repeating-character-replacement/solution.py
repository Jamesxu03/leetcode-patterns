"""
Longest Repeating Character Replacement | NeetCode 150 | Sliding Window | Medium | LeetCode #424
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a window can be turned into one repeated letter if
(window length - count of its most common letter) <= k. Grow the window with r; when it
needs more than k changes, slide l forward. max_freq never needs to go down, because only
a bigger max_freq can produce a longer answer.
Time O(n), space O(26) = O(1).
"""


class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # Step 1: letter counts inside the window, and the highest count seen
        count = {}
        max_freq = 0
        l = 0
        best = 0
        for r in range(len(s)):
            # Step 2: add s[r] to the window and update the top count
            count[s[r]] = count.get(s[r], 0) + 1
            max_freq = max(max_freq, count[s[r]])
            # Step 3: needs more than k replacements? slide the left edge forward
            while (r - l + 1) - max_freq > k:
                count[s[l]] -= 1
                l += 1
            # Step 4: the window is valid; record its length
            best = max(best, r - l + 1)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.characterReplacement("BAAACB", 1) == 4   # "BAAA" -> "AAAA"
    assert sol.characterReplacement("XYZ", 0) == 1      # no replacements allowed
    assert sol.characterReplacement("QQQQ", 2) == 4     # already all the same
    assert sol.characterReplacement("ABCD", 5) == 4     # k bigger than the string
    assert sol.characterReplacement("", 3) == 0         # empty
    assert sol.characterReplacement("AABBBAB", 2) == 6  # "ABBBAB": change the two A's
    print("all tests passed")
