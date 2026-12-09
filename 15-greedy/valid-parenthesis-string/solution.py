"""
Valid Parenthesis String | NeetCode 150 | Greedy | Medium | LeetCode #678
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: instead of trying every meaning of '*', track the RANGE of possible counts of
unmatched '('. '(' raises both ends, ')' lowers both, '*' lowers the low end and raises
the high end. Fail if the high end drops below 0; clamp the low end at 0.
Valid if 0 is still possible at the end (low == 0).
Time O(n), space O(1).
"""


class Solution:
    def checkValidString(self, s: str) -> bool:
        # Step 1: range of possible open-bracket counts: [lo, hi]
        lo = hi = 0
        for ch in s:
            # Step 2: update both ends of the range for this char
            if ch == "(":
                lo += 1
                hi += 1
            elif ch == ")":
                lo -= 1
                hi -= 1
            else:  # '*' could be ')', '' or '('
                lo -= 1
                hi += 1
            # Step 3: even with every '*' as '(' we are short: impossible
            if hi < 0:
                return False
            # Step 4: a negative count is never a real option, so clamp
            if lo < 0:
                lo = 0
        # Step 5: valid if some choice leaves zero open brackets
        return lo == 0


if __name__ == "__main__":
    s = Solution()
    assert s.checkValidString("(*))") is True     # '*' acts as '('
    assert s.checkValidString("((*") is False      # at most one '(' can be closed
    assert s.checkValidString("") is True          # empty is balanced
    assert s.checkValidString("*") is True         # '*' as empty
    assert s.checkValidString(")*(") is False      # starts with an unmatched ')'
    assert s.checkValidString("(*()") is True
    print("all tests passed")
