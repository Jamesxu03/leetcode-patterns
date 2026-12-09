"""
Valid Parentheses | NeetCode 150 | Stack | Easy | LeetCode #20
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a closing bracket must match the most recent opening bracket that is still
unmatched, and "most recent" is exactly the top of a stack. Push openers, pop on
closers, and the string is valid only if every pop matches and nothing is left over.
Time O(n), space O(n).
"""


class Solution:
    def isValid(self, s: str) -> bool:
        # Step 1: map each closing bracket to the opener it must match
        pairs = {")": "(", "]": "[", "}": "{"}
        stack = []
        for ch in s:
            if ch in pairs:
                # Step 2: a closer must match the opener on top of the stack
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()
            else:
                # Step 3: an opener waits on the stack for its closer
                stack.append(ch)
        # Step 4: valid only if every opener got closed
        return not stack


if __name__ == "__main__":
    s = Solution()
    assert s.isValid("([]{})") is True      # nested and side by side
    assert s.isValid("{[()()]}") is True
    assert s.isValid("([)]") is False       # right types, wrong order
    assert s.isValid("((") is False         # openers left over
    assert s.isValid(")") is False          # closer with an empty stack
    assert s.isValid("[") is False
    print("all tests passed")
