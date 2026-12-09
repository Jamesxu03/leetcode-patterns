# Stack

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- Something must be matched with **the most recent unfinished thing**: brackets, tags, operands
  waiting for an operator.
- For every element you need its **next (or previous) greater / smaller** element: "how many days
  until warmer", "how far does this bar extend".
- You process items in order, and a new item can **cancel or absorb** several earlier ones
  (cars merging into a fleet, bars ending rectangles).
- You need "undo"-style history where you also want an O(1) summary of the current state (Min Stack).

## Core idea

A stack is a list where you only touch the end: `append` to push, `pop()` to remove, `[-1]` to peek.
That last-in, first-out order is exactly the order in which nested or "pending" items get resolved.
The most useful variant is the **monotonic stack**: you keep the stack sorted (always increasing or
always decreasing) by popping everything that a new item breaks the order with. Each pop is the
moment you learn an answer for the popped item, and because every item is pushed and popped at most
once, the whole pass is O(n) even with a `while` loop inside the `for` loop.

## How it runs

A monotonic stack pass (here: a decreasing stack answering "next greater element"):

```mermaid
flowchart TD
    A["Empty stack"] --> B["Take next item x at index i"]
    B --> C{"Stack not empty and x beats the top?"}
    C -->|"yes"| D["Pop top j: its answer is decided by i"]
    D --> C
    C -->|"no"| E["Push i"]
    E --> F{"More items?"}
    F -->|"yes"| B
    F -->|"no"| G["Items still on the stack never found an answer"]
```

## Code template

```python
def next_greater_distance(nums):
    # Step 1: default answers, and a stack of indices still waiting for an answer
    res = [0] * len(nums)
    stack = []
    for i, x in enumerate(nums):
        # Step 2: x resolves every waiting item it beats (keeps the stack monotonic)
        while stack and nums[stack[-1]] < x:
            j = stack.pop()
            res[j] = i - j
        # Step 3: x now waits for its own answer
        stack.append(i)
    # Step 4: whatever is left keeps its default answer
    return res
```

Swap `<` for `>` to find the next *smaller* element, and store `(index, value)` tuples when you need
more than the index (see Largest Rectangle).

## Example walkthrough

[Daily Temperatures](daily-temperatures/README.md) is the template above, almost line for line.
With `temperatures = [70, 68, 72, 71, 75]`:

| Day i | Temp | Popped (answer) | Stack of waiting days |
|---|---|---|---|
| 0 | 70 | none | `0` |
| 1 | 68 | none | `0 1` |
| 2 | 72 | day 1 → 1, day 0 → 2 | `2` |
| 3 | 71 | none | `2 3` |
| 4 | 75 | day 3 → 1, day 2 → 2 | `4` |

Answer `[2, 1, 2, 1, 0]`. Day 4 is still waiting at the end, so it keeps 0.

```
stack while waiting (temperatures shown, top on the right):
after day 1:  [70, 68]      decreasing: both still waiting
day 2 = 72:   pops 68, pops 70, then [72]
```

## Common mistakes

- Reading `stack[-1]` without checking the stack is non-empty.
- Storing values when you need **indices** (for distances or widths).
- Getting strict vs non-strict comparison wrong (`<` vs `<=`): decide what "equal" should do.
- Forgetting to handle the items **left on the stack** after the loop (Largest Rectangle,
  Valid Parentheses).

## Watch it

- VisuAlgo: [Stack (push / pop / peek)](https://visualgo.net/en/list?mode=Stack)

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Valid Parentheses](valid-parentheses/README.md) | Easy | Push openers; a closer must match the top |
| [Min Stack](min-stack/README.md) | Medium | Parallel stack of running minimums |
| [Evaluate Reverse Polish Notation](evaluate-reverse-polish-notation/README.md) | Medium | Operator pops two values, pushes the result |
| [Daily Temperatures](daily-temperatures/README.md) | Medium | Decreasing stack of indices waiting for a warmer day |
| [Car Fleet](car-fleet/README.md) | Medium | Sort by position, stack of arrival times, merge if not slower |
| [Largest Rectangle In Histogram](largest-rectangle-in-histogram/README.md) | Hard | Increasing stack; a shorter bar ends taller bars' rectangles |
