"""
Longest Substring Without Repeating Characters | NeetCode 150 | Sliding Window | Medium | LeetCode #3
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep a window s[l..r] with no repeated characters, tracked in a set. Grow it by
moving r; if s[r] is already inside, shrink from the left until it isn't. The answer is
the largest window size seen.
Time O(n), space O(m) where m is the number of distinct characters.
"""


class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Step 1: an empty window and the set of characters inside it
        window = set()
        l = 0
        best = 0
        for r in range(len(s)):
            # Step 2: s[r] would repeat, so shrink from the left until it's gone
            while s[r] in window:
                window.remove(s[l])
                l += 1
            # Step 3: add s[r]; the window has no repeats again
            window.add(s[r])
            # Step 4: record the window size
            best = max(best, r - l + 1)
        return best


if __name__ == "__main__":
    sol = Solution()
    assert sol.lengthOfLongestSubstring("abacdb") == 4   # "bacd" or "acdb"
    assert sol.lengthOfLongestSubstring("") == 0         # empty
    assert sol.lengthOfLongestSubstring("zzzz") == 1     # all the same
    assert sol.lengthOfLongestSubstring("a b!") == 4     # spaces and symbols count
    assert sol.lengthOfLongestSubstring("tmmzuxt") == 5  # repeat far back: "mzuxt"
    print("all tests passed")
