"""
Permutation In String | NeetCode 150 | Sliding Window | Medium | LeetCode #567
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a permutation of s1 is any window of s2 with exactly the same letter counts.
Slide a fixed-size window (length of s1) over s2 and keep `matches` = how many of the
26 letters have equal counts in s1 and in the window. When matches is 26, we found one.
Time O(n) for n = len(s2) (plus O(26) setup), space O(26) = O(1).
"""


class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        # Step 1: letter counts for s1 and for the first window of s2
        c1, c2 = [0] * 26, [0] * 26
        for i in range(len(s1)):
            c1[ord(s1[i]) - ord("a")] += 1
            c2[ord(s2[i]) - ord("a")] += 1
        # Step 2: count how many of the 26 letters already agree
        matches = sum(1 for i in range(26) if c1[i] == c2[i])

        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26:
                return True
            # Step 3: slide right: add s2[r] and fix up matches for that letter
            i = ord(s2[r]) - ord("a")
            c2[i] += 1
            if c2[i] == c1[i]:
                matches += 1
            elif c2[i] == c1[i] + 1:
                matches -= 1
            # Step 4: drop s2[l] from the left and fix up matches for that letter
            i = ord(s2[l]) - ord("a")
            c2[i] -= 1
            if c2[i] == c1[i]:
                matches += 1
            elif c2[i] == c1[i] - 1:
                matches -= 1
            l += 1
        # Step 5: the last window is checked after the loop
        return matches == 26


if __name__ == "__main__":
    sol = Solution()
    assert sol.checkInclusion("ca", "xbacz") is True     # "ac" is in s2
    assert sol.checkInclusion("ca", "xcbza") is False    # c and a never side by side
    assert sol.checkInclusion("abc", "ab") is False      # s1 longer than s2
    assert sol.checkInclusion("aab", "zzbaa") is True    # match at the very end
    assert sol.checkInclusion("q", "q") is True          # same single letter
    print("all tests passed")
