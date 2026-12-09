"""
Minimum Window Substring | NeetCode 150 | Sliding Window | Hard | LeetCode #76
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: grow a window with r until it contains every character of t (with multiplicity).
Then shrink it from the left as long as it still does, recording the smallest valid
window. `have` counts how many distinct characters currently meet their required count,
so the "is it valid?" check is O(1).
Time O(n + m) for n = len(s), m = len(t); space O(m + size of the alphabet).
"""


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""
        # Step 1: how many of each character we need, and how many distinct ones that is
        need_count = {}
        for c in t:
            need_count[c] = need_count.get(c, 0) + 1
        need = len(need_count)
        have = 0
        window = {}
        best_l, best_len = 0, float("inf")
        l = 0
        for r in range(len(s)):
            # Step 2: grow the window; a character may just have reached its target
            c = s[r]
            window[c] = window.get(c, 0) + 1
            if c in need_count and window[c] == need_count[c]:
                have += 1
            # Step 3: while the window is valid, record it and shrink from the left
            while have == need:
                if r - l + 1 < best_len:
                    best_l, best_len = l, r - l + 1
                left = s[l]
                window[left] -= 1
                if left in need_count and window[left] < need_count[left]:
                    have -= 1
                l += 1
        # Step 4: return the smallest window found, or "" if none was valid
        return s[best_l:best_l + best_len] if best_len != float("inf") else ""


if __name__ == "__main__":
    sol = Solution()
    assert sol.minWindow("CBDAEBA", "AB") == "BA"
    assert sol.minWindow("x", "x") == "x"                 # whole string
    assert sol.minWindow("a", "aa") == ""                 # not enough a's
    assert sol.minWindow("hello", "z") == ""              # character missing
    assert sol.minWindow("AABQA", "AA") == "AA"           # needs two copies
    assert sol.minWindow("ZZqZZpZ", "pq") == "qZZp"       # case-sensitive, spread out
    print("all tests passed")
