# Implement Trie Prefix Tree

**NeetCode 150** · Tries · Medium · LeetCode #208

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a `Trie` class (a prefix tree) for lowercase words with three operations: add a word, check
whether an exact word was added, and check whether any added word begins with a given prefix.

```python
class Trie:
    def __init__(self) -> None
    def insert(self, word: str) -> None
    def search(self, word: str) -> bool
    def startsWith(self, prefix: str) -> bool
```

**Example:** after inserting `"car"`, `"cart"` and `"cat"`: `search("ca")` → `False` (no word is
exactly "ca"), `startsWith("ca")` → `True`, `search("cart")` → `True`, `search("carts")` → `False`.

## Key idea

Store words as paths of letters from a shared root, one node per letter. Words that start the same
share nodes, so the check "does anything start with `ca`?" is just "can I walk c → a?", in
O(length of prefix) no matter how many words are stored. A flag on the node where a word stops
separates real words from mere prefixes. A plain set of words would need to scan every word for
`startsWith`, which is O(n · L).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Node shape:** `children` (dict letter → node) and `is_end` (bool).
2. **Insert, walk and create:** for each letter, create the child if it's missing, then move into it.
3. **Mark the end:** set `is_end = True` on the last node.
4. **Walk a string:** follow the letters from the root; return `None` as soon as one is missing.
5. **Search vs prefix:** `search` needs the walk to succeed **and** `is_end`; `startsWith` only
   needs the walk to succeed.

## Visual

The trie after inserting `car`, `cart`, `cat` (`end` marks `is_end = True`):

```mermaid
flowchart TD
    R["root"] -->|"c"| C["c"]
    C -->|"a"| A["a"]
    A -->|"r"| N1["r, end: car"]
    A -->|"t"| N2["t, end: cat"]
    N1 -->|"t"| N3["t, end: cart"]
```

Trace of the operations:

| Operation | Path walked | Nodes created | Result |
|---|---|---|---|
| `insert("car")` | root → c → a → r | c, a, r | r.is_end = True |
| `insert("cart")` | root → c → a → r → t | t (under r) | t.is_end = True |
| `insert("cat")` | root → c → a → t | t (under a) | t.is_end = True |
| `search("ca")` | root → c → a | — | a.is_end is False → `False` |
| `startsWith("ca")` | root → c → a | — | path exists → `True` |
| `search("carts")` | root → c → a → r → t → (no s) | — | missing letter → `False` |

## Complexity

- **Time:** O(L) for each `insert`, `search` and `startsWith`, where L is the word or prefix length.
- **Space:** O(total letters inserted) in the worst case (no shared prefixes).

The brute force (keep a list of words and scan it) is O(n · L) for every query.

## Common mistakes

- Having `search` return `True` as soon as the path exists, which makes every prefix count as a word.
- Marking `is_end` on every node along the way instead of only the last one.
- Sharing one mutable default (like `children={}` in the signature) between all nodes.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [implement-trie-prefix-tree](https://leetcode.com/problems/implement-trie-prefix-tree/)
