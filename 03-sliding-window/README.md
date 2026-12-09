# Sliding Window

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- The question is about a **contiguous** piece of an array or string: "longest substring …",
  "shortest subarray …", "every window of size k …".
- Brute force would look at all O(n²) substrings/subarrays.
- Adding one element on the right and removing one on the left can be done cheaply (a set, a
  counter, a running max/min).
- There's a "validity" rule (no repeats, at most k changes, contains all of t) that gets
  easier to satisfy as the window shrinks.

## Core idea
Keep two indices `l` and `r` that mark a window `[l, r]`. Move `r` forward one step at a time to
**grow** the window and update some state (a set, letter counts, a deque). When the window breaks
the rule (or, for "minimum" problems, while it still satisfies it), move `l` forward to **shrink**
it, undoing the state for the element that leaves. Both pointers only ever move right, so each
element enters and leaves once: O(n) total. Fixed-size windows (Permutation In String, Sliding
Window Maximum) move `l` and `r` together; variable-size windows let `l` catch up only when needed.

## How it runs

```mermaid
flowchart TD
    A["l = 0, empty window state"] --> B["Move r right: add element r to the state"]
    B --> C{"Window breaks the rule?"}
    C -->|"yes"| D["Remove element l from the state, l = l + 1"]
    D --> C
    C -->|"no"| E["Window is valid: update the answer with its size"]
    E --> F{"More elements?"}
    F -->|"yes"| B
    F -->|"no"| G["Return the answer"]
```

## Code template
```python
def longest_valid_window(s: str) -> int:
    # Step 1: window state and left edge
    state = {}
    l = 0
    best = 0
    for r in range(len(s)):
        # Step 2: grow: add s[r] to the state
        state[s[r]] = state.get(s[r], 0) + 1
        # Step 3: shrink while the window breaks the rule (here: a repeated character)
        while state[s[r]] > 1:
            state[s[l]] -= 1
            l += 1
        # Step 4: the window [l, r] is valid: record it
        best = max(best, r - l + 1)
    return best
```

For "shortest window" problems flip steps 3 and 4: *while* the window is valid, record it and
then shrink (see Minimum Window Substring).

## Example walkthrough
[Longest Substring Without Repeating Characters](longest-substring-without-repeating-characters/README.md)
with `s = "abacdb"`:

1. `r = 0, 1`: window `ab`, no repeats, best 2.
2. `r = 2` adds `a`, a repeat: shrink, dropping `a` at `l = 0`; window `ba`.
3. `r = 3, 4`: window `bacd`, best 4.
4. `r = 5` adds `b`, a repeat: drop `b` at `l = 1`; window `acdb`, still 4.

Answer 4, with each character added once and removed at most once. The problem's README has the
diagram and full trace table.

## Common mistakes
- Shrinking with `if` instead of `while`, so the window can stay invalid.
- Window length off by one: it's `r - l + 1`.
- Forgetting to undo the state for `s[l]` before moving `l`.
- For fixed-size windows: forgetting to check the very last window after the loop.

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Best Time to Buy And Sell Stock](best-time-to-buy-and-sell-stock/README.md) | Easy | Buy pointer jumps to any cheaper day; measure profit otherwise |
| [Longest Substring Without Repeating Characters](longest-substring-without-repeating-characters/README.md) | Medium | Set of window characters; shrink while the new one repeats |
| [Longest Repeating Character Replacement](longest-repeating-character-replacement/README.md) | Medium | Valid while `length - max_freq <= k`; max_freq never decreases |
| [Permutation In String](permutation-in-string/README.md) | Medium | Fixed window of len(s1); track how many of 26 counts match |
| [Minimum Window Substring](minimum-window-substring/README.md) | Hard | Grow until `have == need`, then shrink while still valid |
| [Sliding Window Maximum](sliding-window-maximum/README.md) | Hard | Monotonic decreasing deque of indices; front is the max |
