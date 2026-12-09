# Word Search II

**NeetCode 150** · Tries · Hard · LeetCode #212

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get a grid of letters and a list of words. A word can be "drawn" on the grid by starting on
any cell and stepping up, down, left or right to spell it, never using the same cell twice in one
word. Return every word from the list that can be drawn (each once, in any order).

```python
def findWords(self, board: List[List[str]], words: List[str]) -> List[str]
```

**Example:**

```
c a t
o r e        words = ["cat", "core", "dog", "cart", "toe", "rod"]
d o g        answer (any order) = ["cat", "core", "dog", "rod"]
```

`cart` fails because no `t` touches the `r`; `toe` fails because no `o` touches the `t`.

## Key idea

Running the single-word search (Word Search I) once per word repeats the same board walks over
and over. Instead, load all words into a **trie** and do one backtracking DFS per cell that moves
through the board and the trie **together**: as soon as the letters so far are not a prefix of any
word, that path is abandoned. Two extra tricks keep it fast: clear a word once found (no
duplicates), and delete trie leaves that have nothing left to find, so later searches skip them.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Build the trie:** insert every word and store the full word on its last node.
2. **Step into the trie:** `dfs(r, c, parent)` moves to `parent.children[board[r][c]]`.
3. **Record a word:** if the node holds a word, add it to `found` and set it to `None`.
4. **Mark and explore:** set the cell to `#` (used), then recurse into in-bounds neighbours whose
   letter is a child of the current trie node.
5. **Restore and prune:** put the letter back; if the trie node now has no children and no word,
   delete it from its parent.
6. **Start everywhere:** call `dfs` from each cell whose letter is a child of the root.

## Visual

The DFS started from the `c` in the top-left corner (neighbour order: down, up, right, left):

```mermaid
flowchart TD
    A["start at row 0 col 0: c"] -->|"down"| B["row 1 col 0: o, path co"]
    B -->|"right"| C["row 1 col 1: r, path cor"]
    C -->|"right"| D["row 1 col 2: e, core FOUND, prune"]
    A -->|"right"| E["row 0 col 1: a, path ca"]
    E -->|"down"| F["row 1 col 1: r, path car, dead end"]
    E -->|"right"| G["row 0 col 2: t, cat FOUND, prune"]
```

Trace of that DFS:

| # | Cell (r, c) | Letter | Trie path | What happens |
|---|---|---|---|---|
| 1 | (0, 0) | c | c | not a word; try neighbours |
| 2 | (1, 0) | o | co | down from c; `d` below is not a child of `co` |
| 3 | (1, 1) | r | cor | `o` below and `a` above are not children |
| 4 | (1, 2) | e | core | **found "core"**; leaf → pruned, then `cor` and `co` pruned on the way back |
| 5 | (0, 1) | a | ca | back at c, try right |
| 6 | (1, 1) | r | car | only child is `t`, no `t` next to this r → dead end (kept, `cart` still possible) |
| 7 | (0, 2) | t | cat | **found "cat"**; leaf → pruned |

Later starts find `rod` (r → o below → d) and `dog` (bottom row).

## Complexity

- **Time:** O(R · C · 4 · 3^(L−1)) worst case: from each cell the first step has 4 directions and
  each later step at most 3 (you can't go back), for words up to length L. Pruning makes the real
  cost much smaller.
- **Space:** O(total letters in `words`) for the trie, plus O(L) recursion depth.

The brute force (run Word Search I for each word) is O(W · R · C · 3^L) for W words.

## Common mistakes

- Not clearing `node.word` after finding it, so the same word is reported from two paths.
- Forgetting to restore the cell after exploring, which breaks searches from other start cells.
- Stopping the DFS at the first found word; a longer word may continue past it (`oa` and `oae`).
- Skipping the pruning step: still correct, but big boards with many shared prefixes can time out.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [word-search-ii](https://leetcode.com/problems/word-search-ii/)
