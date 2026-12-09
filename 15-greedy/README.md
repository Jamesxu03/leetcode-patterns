# Greedy

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it
- One pass with a running value seems enough: "maximum", "minimum number of steps", "can you reach".
- A local rule can be argued to never hurt: "the smallest card must start a group", "a negative
  running sum never helps".
- A DP solution exists but only ever uses the best previous choice, so the table collapses to one
  or two variables.
- Input sizes (around 10^5) rule out O(n²) and the problem doesn't need sorting-plus-search.

## Core idea
Make the locally best decision at each step and never undo it. The hard part isn't the code (it's
usually a single loop) but the **argument** that the local choice is safe: show that any optimal
answer can be changed to agree with your choice without getting worse (an exchange argument), or
that the options you throw away are already dominated. Typical shapes: keep a running best and reset
it when it turns bad (Kadane), track the farthest reach (Jump Game), or track a range of possible
values instead of one (Valid Parenthesis String). If you can't convince yourself the choice is
safe, try a small counter-example, and fall back to DP if one exists.

## How it runs
```mermaid
flowchart TD
    A["sort or precompute if needed"] --> B["initialise running state"]
    B --> C["take next item"]
    C --> D{"does the item break the current state?"}
    D -->|"yes"| E["reset or restart the state"]
    D -->|"no"| F["extend the state with the item"]
    E --> G["update the best answer"]
    F --> G
    G --> H{"items left?"}
    H -->|"yes"| C
    H -->|"no"| I["return the best answer"]
```

## Code template
```python
def greedy(items):
    # Step 1: precompute what the local rule needs (sort, last index, totals...)
    best = float("-inf")
    cur = 0
    for x in items:
        # Step 2: if the running state can only hurt from here, reset it
        if cur < 0:
            cur = 0
        # Step 3: make the local choice
        cur += x
        # Step 4: record the best seen so far
        best = max(best, cur)
    return best
```

## Example walkthrough
[Maximum Subarray](maximum-subarray/README.md) with `nums = [-3, 4, -1, 2, -5, 3]`. The local rule:
"a running sum below 0 can never help what comes next, so drop it".

| x | cur before | Reset? | cur after | best |
|---|---|---|---|---|
| −3 | 0 | no | −3 | −3 |
| 4 | −3 | **yes** | 4 | 4 |
| −1 | 4 | no | 3 | 4 |
| 2 | 3 | no | 5 | **5** |
| −5 | 5 | no | 0 | 5 |
| 3 | 0 | no | 3 | 5 |

The block `[4, -1, 2]` wins with 5. The reset at `4` is the greedy decision: keeping `-3` could only
make every later sum smaller.

## Common mistakes
- Trusting a greedy rule without testing a small counter-example (e.g. always taking the biggest jump
  in Jump Game II is wrong; taking the biggest **reach** is right).
- Initialising the answer to 0 when all values can be negative.
- Forgetting the cheap global check first (Gas Station's total gas vs total cost, Hand of Straights'
  divisibility).
- Updating the running state in the wrong order (reset after adding instead of before).

## Problems in this category
| Problem | Difficulty | Key trick |
|---|---|---|
| [Maximum Subarray](maximum-subarray/README.md) | Medium | reset the running sum when it goes negative |
| [Jump Game](jump-game/README.md) | Medium | move the goal backwards from the end |
| [Jump Game II](jump-game-ii/README.md) | Medium | BFS levels as windows of reach |
| [Gas Station](gas-station/README.md) | Medium | total check, then restart after any dry point |
| [Hand of Straights](hand-of-straights/README.md) | Medium | the smallest card must start a group |
| [Merge Triplets to Form Target Triplet](merge-triplets-to-form-target-triplet/README.md) | Medium | skip overshooters, collect exact matches |
| [Partition Labels](partition-labels/README.md) | Medium | stretch the piece to each letter's last index |
| [Valid Parenthesis String](valid-parenthesis-string/README.md) | Medium | track a range lo..hi of open counts |
