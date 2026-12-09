"""
Evaluate Reverse Polish Notation | NeetCode 150 | Stack | Medium | LeetCode #150
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: in postfix order an operator always applies to the two most recent values,
so keep values on a stack; on an operator pop two, combine them, push the result.
Division truncates toward zero.
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # Step 1: a stack of values waiting for an operator
        stack = []
        ops = {"+", "-", "*", "/"}
        for tok in tokens:
            if tok in ops:
                # Step 2: pop the right operand first, then the left one
                b = stack.pop()
                a = stack.pop()
                # Step 3: apply the operator and push the result back
                if tok == "+":
                    stack.append(a + b)
                elif tok == "-":
                    stack.append(a - b)
                elif tok == "*":
                    stack.append(a * b)
                else:
                    stack.append(int(a / b))  # truncate toward zero, not floor
            else:
                # Step 4: a number just waits on the stack
                stack.append(int(tok))
        # Step 5: the single value left is the answer
        return stack[0]


if __name__ == "__main__":
    s = Solution()
    assert s.evalRPN(["6", "2", "-", "3", "*"]) == 12   # (6 - 2) * 3
    assert s.evalRPN(["10", "3", "/"]) == 3
    assert s.evalRPN(["7", "-2", "/"]) == -3            # -3.5 truncates to -3
    assert s.evalRPN(["-9", "4", "/"]) == -2            # -2.25 truncates to -2
    assert s.evalRPN(["42"]) == 42                      # a lone number
    assert s.evalRPN(["1", "2", "3", "*", "+", "5", "-"]) == 2  # 1 + 2*3 - 5
    print("all tests passed")
