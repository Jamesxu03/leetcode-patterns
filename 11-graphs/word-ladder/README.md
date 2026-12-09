# Word Ladder

**NeetCode 150** · Graphs · Hard · LeetCode #127

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You start with `beginWord` and want to reach `endWord` by changing **one letter at a time**,
where every word you pass through (after the first) must be in `wordList`. All words have the
same length. Return the number of words in the shortest such chain, counting both ends, or `0`
if no chain exists.

```python
def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int
```

**Example:** `beginWord = "cat"`, `endWord = "dog"`, `wordList = ["cot", "cog", "dog", "cut"]` →
`4` (cat → cot → cog → dog).

## Key idea

Words are nodes; two words are connected if they differ in exactly one position. "Shortest
chain" in an unweighted graph means **BFS**. The hard part is finding neighbours quickly:
comparing every pair of words is O(N² · M). Instead, file each word under its M **wildcard
patterns** (`cot` → `*ot`, `c*t`, `co*`). Two words are neighbours exactly when they share a
pattern, so a word's neighbours are just the other words in its M buckets.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Early exit:** if `endWord` isn't in `wordList`, return `0`.
2. **Pattern buckets:** for every word (plus `beginWord`), add it to the bucket of each pattern.
3. **BFS by levels:** start with `[beginWord]` and `length = 1`; each full level processed adds 1.
4. **Neighbours via buckets:** for each pattern of the popped word, queue every unseen word in
   that bucket. Return `length` when `endWord` is popped.
5. **Not reachable:** if the queue empties, return `0`.

## Visual

The word graph for the example: each edge is labelled with the pattern the two words share, and
each word with the BFS level where it is first reached.

```mermaid
flowchart LR
    W1["cat, level 1"] -->|"c*t"| W2["cot, level 2"]
    W1 -->|"c*t"| W3["cut, level 2"]
    W2 -->|"co*"| W4["cog, level 3"]
    W4 -->|"*og"| W5["dog, level 4"]
```

Pattern buckets that matter here: `c*t → [cot, cut, cat]`, `co* → [cot, cog]`, `*og → [cog, dog]`.

Trace of the BFS:

| Level (`length`) | Words popped | New words queued (via pattern) | Queue for next level |
|---|---|---|---|
| 1 | cat | cot, cut (`c*t`) | cot, cut |
| 2 | cot, cut | cog (`co*`) | cog |
| 3 | cog | dog (`*og`) | dog |
| 4 | dog | it's `endWord` → **return 4** | |

## Complexity

- **Time:** O(M² · N) for N words of length M: each word has M patterns, and building each
  pattern string costs M; BFS touches each pattern of each word a constant number of times.
- **Space:** O(M² · N) for the buckets (N · M pattern keys of length M).

Brute force: build the graph by comparing every pair of words, O(N² · M), then BFS.

## Common mistakes

- Returning the number of **changes** (3) instead of the number of **words** (4).
- Forgetting to check that `endWord` is in the list.
- Marking a word as seen when it's popped instead of when it's queued, so it's queued many times.
- Trying all 26 letters at each position is also fine (O(26 · M² · N)), but don't forget to
  remove used words or track `seen`.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [word-ladder](https://leetcode.com/problems/word-ladder/)
