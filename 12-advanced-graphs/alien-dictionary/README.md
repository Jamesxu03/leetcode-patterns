# Alien Dictionary

**NeetCode 150** · Advanced Graphs · Hard · LeetCode #269

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

An alien language uses lowercase English letters, but in an unknown alphabetical order. You get
a list of words that is already sorted in that alien order. Work out an ordering of all the letters
that appear which is consistent with the list. Any consistent order is accepted. If the list
contradicts itself, return `""`. (Premium on LeetCode; NeetCode calls the method `foreignDictionary`,
LeetCode calls it `alienOrder`. The solution file provides both names.)

```python
def foreignDictionary(self, words: List[str]) -> str
```

**Example:** `words = ["tk", "tm", "kt", "mm"]` → `"tkm"`. From `tk < tm` we learn k before m;
from `tm < kt` we learn t before k. So the alphabet is t, k, m.

## Key idea

Compare **neighbouring** words only: the first position where they differ gives one rule
"letter a comes before letter b"; nothing after that position says anything. The rules form a
directed graph on the letters, and a valid alphabet is a **topological order** of it. Kahn's BFS
finds one and also detects a cycle (some letters never reach in-degree 0). Trying all orderings of
up to 26 letters would be 26! permutations.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Every letter is a node:** collect each letter that appears, with an empty set of rules and
   in-degree 0. Letters with no rules still have to be in the answer.
2. **Compare neighbouring words:** find the first differing position and add the edge
   `a[i] → b[i]` (once). If the words never differ but the first is **longer** (like `"abc"` before
   `"ab"`), the input is invalid: return `""`.
3. **Kahn's BFS:** queue every letter with in-degree 0. Pop a letter, append it to the order, and
   lower the in-degree of the letters it points to; queue any that hit 0.
4. **Detect a cycle:** if the order is shorter than the number of letters, some letters were stuck
   in a cycle: return `""`.

## Visual

Rules found from `["wq", "we", "qe", "eq", "er"]`:

```mermaid
flowchart LR
    W["w"] -->|"from we vs qe"| Q["q"]
    Q -->|"from wq vs we"| E["e"]
    Q -->|"from eq vs er"| R["r"]
```

| Pair compared | First difference | Rule added |
|---|---|---|
| wq / we | position 1: q vs e | q → e |
| we / qe | position 0: w vs q | w → q |
| qe / eq | position 0: q vs e | q → e (already known) |
| eq / er | position 1: q vs r | q → r |

Kahn's BFS trace:

Starting in-degrees (w, q, e, r) are 0, 1, 1, 1, so the queue starts as `[w]`.

| Step | Queue before | Pop | In-degrees after (w, q, e, r) | Order |
|---|---|---|---|---|
| 1 | [w] | w | 0, 0, 1, 1 → queue q | w |
| 2 | [q] | q | 0, 0, 0, 0 → queue e, r | wq |
| 3 | [e, r] | e | unchanged | wqe |
| 4 | [r] | r | unchanged | wqer |

`"wqer"` (or `"wqre"`, both are valid since nothing orders e and r).

## Complexity

- **Time:** O(C), where C is the total number of characters across all words. Each neighbouring
  pair is scanned once, and the graph has at most 26 nodes and 26² edges.
- **Space:** O(U + R) for U distinct letters and R rules, at most O(26²).

Brute force: try all permutations of the letters and check the list against each, O(U! · C).

## Common mistakes

- Comparing **every** pair of words, or using letters after the first difference: only the first
  difference of neighbouring words is a real rule.
- Missing the prefix case: `["abc", "ab"]` has no differing letter but is still invalid.
- Forgetting letters that appear in no rule: they still belong in the output.
- Adding the same edge twice and counting its in-degree twice, so the letter never reaches 0.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [alien-dictionary](https://leetcode.com/problems/alien-dictionary/)
