"""
Min Stack | NeetCode 150 | Stack | Medium | LeetCode #155
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: keep a second stack in lockstep with the main one. Its top always holds the
minimum of everything currently in the main stack, so push, pop, top and getMin
are all a single list operation.
Time O(1) per operation, space O(n).
"""


class MinStack:
    def __init__(self):
        # Step 1: a normal stack plus a parallel stack of running minimums
        self.stack = []
        self.min_stack = []

    def push(self, val: int) -> None:
        # Step 2: push the value, and push the smaller of val and the current minimum
        self.stack.append(val)
        if self.min_stack:
            val = min(val, self.min_stack[-1])
        self.min_stack.append(val)

    def pop(self) -> None:
        # Step 3: pop both stacks together so they stay aligned
        self.stack.pop()
        self.min_stack.pop()

    def top(self) -> int:
        # Step 4: the answers are just the two tops
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min_stack[-1]


if __name__ == "__main__":
    ms = MinStack()
    ms.push(6)
    ms.push(3)
    ms.push(8)
    assert ms.getMin() == 3 and ms.top() == 8
    ms.pop()                                   # removes 8, min stays 3
    assert ms.getMin() == 3 and ms.top() == 3
    ms.pop()                                   # removes 3, min goes back to 6
    assert ms.getMin() == 6 and ms.top() == 6

    dup = MinStack()                           # duplicate minimums
    dup.push(2)
    dup.push(2)
    dup.pop()
    assert dup.getMin() == 2

    neg = MinStack()                           # negative numbers
    neg.push(-1)
    neg.push(-5)
    neg.push(0)
    assert neg.getMin() == -5
    print("all tests passed")
