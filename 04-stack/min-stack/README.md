# Min Stack

**NeetCode 150** · Stack · Medium · LeetCode #155

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a stack class that, besides the usual push, pop and peek-at-top, can also tell you the
smallest value currently inside it. Every one of these operations has to run in constant time.
Pop, top and getMin are only called when the stack is not empty.

```python
class MinStack:
    def __init__(self): ...
    def push(self, val: int) -> None: ...
    def pop(self) -> None: ...
    def top(self) -> int: ...
    def getMin(self) -> int: ...
```

**Example:** push 6, push 3, push 8 → `getMin()` is 3. Pop twice (removing 8 and 3) →
`getMin()` is 6 again.

## Key idea

A single "current min" variable breaks the moment you pop the minimum: you don't know what the
previous minimum was. So **remember the minimum at every height of the stack**: a second stack
whose entry `i` is the min of the main stack's first `i + 1` values. Popping both together
automatically restores the old minimum. Scanning the stack for the min would be O(n) per call.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Two stacks:** `stack` for the values, `min_stack` for the running minimums.
2. **Push both:** append `val` to `stack`, and append `min(val, min_stack[-1])` (or just `val`
   if it is the first element) to `min_stack`.
3. **Pop both:** pop from both stacks so they always have the same height.
4. **Read the tops:** `top()` is `stack[-1]`, `getMin()` is `min_stack[-1]`.

## Visual

```mermaid
flowchart LR
    A["push val"] --> B["stack: append val"]
    B --> C{"min_stack empty?"}
    C -->|"yes"| D["min_stack: append val"]
    C -->|"no"| E["min_stack: append min of val and its top"]
    F["pop"] --> G["pop stack and min_stack together"]
    H["getMin"] --> I["return top of min_stack"]
```

Trace for push 6, push 3, push 8, pop, pop:

| Step | Operation | `stack` | `min_stack` | `getMin()` would return |
|---|---|---|---|---|
| 1 | push 6 | `[6]` | `[6]` | 6 |
| 2 | push 3 | `[6, 3]` | `[6, 3]` | 3 |
| 3 | push 8 | `[6, 3, 8]` | `[6, 3, 3]` | 3 |
| 4 | pop | `[6, 3]` | `[6, 3]` | 3 |
| 5 | pop | `[6]` | `[6]` | 6 |

The two stacks side by side after step 3. Each row is "value, min of everything at or below it":

```
   stack   min_stack
  |  8  |   |  3  |   <- top: min of {6, 3, 8} is 3
  |  3  |   |  3  |
  |  6  |   |  6  |
  +-----+   +-----+
```

## Complexity

- **Time:** O(1) for every operation. Each is one or two list appends/pops.
- **Space:** O(n). The second stack doubles the storage.

The brute force keeps one stack and scans it in `getMin()`, which is O(n) per call.

## Common mistakes

- Keeping a single `self.min` variable: after popping the minimum you can't recover the previous one.
- Only pushing onto `min_stack` when `val` is strictly smaller: then duplicates of the minimum
  break pops unless you also handle `<=` carefully. Pushing every time avoids this.
- Forgetting to pop `min_stack` in `pop()`, so the two stacks drift out of sync.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [min-stack](https://leetcode.com/problems/min-stack/)
