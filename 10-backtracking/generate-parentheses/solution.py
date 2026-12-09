"""
Generate Parentheses | NeetCode 150 | Backtracking | Medium | LeetCode #22
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: build the string one character at a time and only ever make a legal move:
add "(" while fewer than n have been opened, add ")" only while it has an
unmatched "(" to close. Every string that reaches length 2n is then valid.
Time O(4^n / sqrt(n)) (the number of valid strings, times n to copy), space O(n).
"""
from typing import List


class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Step 1: answer list and the characters on the current path
        res = []
        stack = []

        def dfs(opened: int, closed: int) -> None:
            # Step 2: base case - n pairs used up, the string is complete and valid
            if opened == closed == n:
                res.append("".join(stack))
                return
            # Step 3: we may open a new bracket while we have some left
            if opened < n:
                stack.append("(")
                dfs(opened + 1, closed)
                stack.pop()
            # Step 4: we may close only if there is an unmatched open bracket
            if closed < opened:
                stack.append(")")
                dfs(opened, closed + 1)
                stack.pop()

        dfs(0, 0)
        return res


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.generateParenthesis(2)) == ["(())", "()()"]
    assert s.generateParenthesis(1) == ["()"]                              # smallest input
    assert sorted(s.generateParenthesis(3)) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    assert len(s.generateParenthesis(4)) == 14                             # Catalan number C4
    assert len(set(s.generateParenthesis(5))) == 42                        # C5, all distinct
    print("all tests passed")
