# Backtracking

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- The question asks for **all** of something: all subsets, all orderings, all combinations, all
  valid boards or strings.
- The input is small (n around 10 to 20), which hints that an exponential answer is expected.
- An answer is built from a sequence of choices, and some partial choices can already be
  ruled out (too big a sum, an attacked square, a non-palindrome piece).
- A grid/path search where a cell can't be reused on the same path (Word Search).

## Core idea

Picture every possible sequence of decisions as a tree: the root is "nothing chosen yet", each
edge is one choice, and each leaf is a complete candidate. Backtracking is a DFS over that tree
using **one shared, mutable path**: make a choice (append / mark), recurse into the rest, then
**undo** the choice (pop / unmark) before trying the next option. Whenever a partial path can't
possibly lead to a valid answer, return early (pruning) and skip that whole subtree. Record a
**copy** of the path when it's a complete answer.

## How it runs

```mermaid
flowchart TD
    A["dfs with current path"] --> B{"Path is a complete answer?"}
    B -->|"yes"| C["Record a copy of path, return"]
    B -->|"no"| D["Take the next option"]
    D --> E{"Option still valid?"}
    E -->|"no, prune"| G{"More options?"}
    E -->|"yes"| F["Choose: add to path"]
    F --> H["Recurse: dfs on the rest"]
    H --> I["Un-choose: remove from path"]
    I --> G
    G -->|"yes"| D
    G -->|"no"| J["Return to the caller"]
```

## Code template

```python
def backtrack_all(items):
    # Step 1: the answer list and the shared path
    res, path = [], []

    def dfs(start):
        # Step 2: base case - record a COPY of a complete answer
        if is_complete(path):
            res.append(path.copy())
            return
        for i in range(start, len(items)):
            # Step 3: prune options that can't lead anywhere (or duplicate a sibling)
            if not is_valid(path, items[i]):
                continue
            # Step 4: choose, explore, un-choose
            path.append(items[i])
            dfs(i + 1)          # i + 1: use each item once; i: allow reuse; 0 + used[]: permutations
            path.pop()

    dfs(0)
    return res
```

Three knobs cover most problems in this list:

| What changes | Subsets / combinations | Reuse allowed | Permutations |
|---|---|---|---|
| Next call | `dfs(i + 1)` | `dfs(i)` | `dfs()` with a `used` array |
| Duplicates in input | sort + skip `nums[i] == nums[i-1]` when `i > start` | same | sort + skip if the equal previous one is unused |

## Example walkthrough

[Subsets](subsets/README.md) with `nums = [2, 9]`: each element is either taken or skipped.

1. `dfs(0)`, path `[]`: take 2 → `dfs(1)` with `[2]`.
2. `dfs(1)`, path `[2]`: take 9 → `dfs(2)` with `[2, 9]` → complete, record `[2, 9]`.
3. Undo 9; skip 9 → `dfs(2)` with `[2]` → record `[2]`.
4. Back at `dfs(0)`: undo 2; skip 2 → `dfs(1)` with `[]`.
5. Take 9 → record `[9]`; undo; skip 9 → record `[]`.

Result: `[[2, 9], [2], [9], []]`. The decision tree and full trace are in the
[Subsets README](subsets/README.md#visual).

## Common mistakes

- Appending `path` instead of `path.copy()`: every recorded answer is the same list object and
  ends up empty.
- Forgetting the undo step (pop / unmark / remove from a set), so choices leak into sibling branches.
- Skipping duplicates at the wrong level: compare with the previous element only when `i > start`
  (same level), not across levels.
- Missing the pruning check, which turns a fast search into a timeout (or infinite recursion when
  reuse is allowed).

## Watch it

- VisuAlgo: [Recursion tree](https://visualgo.net/en/recursion). Shows how a recursive function
  expands into a tree of calls, which is exactly the decision tree backtracking walks.

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Subsets](subsets/README.md) | Medium | Include/skip each element; record at depth n |
| [Combination Sum](combination-sum/README.md) | Medium | "Use again" stays at `i`, "skip" moves to `i + 1`; stop when sum exceeds target |
| [Combination Sum II](combination-sum-ii/README.md) | Medium | Sort; skip equal values at the same level (`j > start`); `break` when too big |
| [Permutations](permutations/README.md) | Medium | Loop over all positions each level, with a `used` array |
| [Subsets II](subsets-ii/README.md) | Medium | Sort; when skipping a value, skip all its copies |
| [Generate Parentheses](generate-parentheses/README.md) | Medium | Open while `opened < n`, close while `closed < opened` |
| [Word Search](word-search/README.md) | Medium | DFS from every cell; mark the cell on the path, restore it after |
| [Palindrome Partitioning](palindrome-partitioning/README.md) | Medium | Branch on where the next piece ends; only recurse if the piece is a palindrome |
| [Letter Combinations of a Phone Number](letter-combinations-of-a-phone-number/README.md) | Medium | One recursion level per digit, one branch per letter |
| [N Queens](n-queens/README.md) | Hard | One queen per row; sets for columns, `r + c` and `r - c` diagonals |
