"""
Valid Palindrome | NeetCode 150 | Two Pointers | Easy | LeetCode #125
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: put one pointer at each end. Skip anything that isn't a letter or digit, compare
the two characters ignoring case, and walk the pointers toward the middle. No cleaned-up
copy of the string is needed.
Time O(n), space O(1).
"""


class Solution:
    def isPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        while l < r:
            # Step 1: move l right past anything that isn't a letter or digit
            while l < r and not s[l].isalnum():
                l += 1
            # Step 2: move r left past anything that isn't a letter or digit
            while l < r and not s[r].isalnum():
                r -= 1
            # Step 3: compare the two characters, ignoring case
            if s[l].lower() != s[r].lower():
                return False
            # Step 4: both match, so move both pointers inward
            l += 1
            r -= 1
        return True


if __name__ == "__main__":
    sol = Solution()
    assert sol.isPalindrome("Top spot!") is True        # case and punctuation ignored
    assert sol.isPalindrome("Step on no pets") is True
    assert sol.isPalindrome("hello") is False
    assert sol.isPalindrome("") is True                 # empty string
    assert sol.isPalindrome("?!.") is True              # nothing left after cleaning
    assert sol.isPalindrome("1a2") is False             # digits count as characters
    print("all tests passed")
