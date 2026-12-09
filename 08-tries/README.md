# Tries

> This pattern explanation is AI-assisted; the solution code in each problem folder is my own.
> My own timed attempts are logged separately in [`tracker/log.csv`](../tracker/log.csv).

## When to use it

- Many lookups by **prefix**: "does any word start with ...", autocomplete, longest common prefix.
- Wildcard matching against a dictionary (a `.` that stands for any letter).
- Searching a grid or a long text for **many words at once**: one trie lets one search cover all of them.
- A hash set would work for exact words but can't answer prefix questions without scanning everything.

## Core idea

A trie stores words as paths from a shared root, one node per letter. Each node maps a letter to a
child and has a marker for "a word ends here". Words with a common start share nodes, so checking a
prefix of length L costs O(L) no matter how many words are stored. Searches become walks: follow
one child for a known letter, try all children for a wildcard, and walk the trie in lockstep with a
board DFS to cut off any path that isn't the start of a word.

## How it runs

Walking a string down the trie (insert creates missing nodes instead of failing):

```mermaid
flowchart TD
    A["node = root, i = 0"] --> B{"i = length of the word?"}
    B -->|"yes"| C{"Exact word needed?"}
    C -->|"yes"| D["Return node is_end"]
    C -->|"no, prefix"| E["Return True"]
    B -->|"no"| F{"Letter at i is a child of node?"}
    F -->|"no"| G["Return False, or create it when inserting"]
    F -->|"yes"| H["node = that child, i = i + 1"]
    H --> B
```

## Code template

```python
class TrieNode:
    def __init__(self):
        self.children = {}      # letter -> TrieNode
        self.is_end = False     # or self.word = None to store the whole word


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        # Step 1: walk down, creating missing nodes
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        # Step 2: mark where the word ends
        node.is_end = True

    def walk(self, s):
        # Step 3: follow s; None if it falls off the trie
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word):
        # Step 4: exact words need the end marker, prefixes don't
        node = self.walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix):
        return self.walk(prefix) is not None
```

## Example walkthrough

[Implement Trie Prefix Tree](implement-trie-prefix-tree/README.md), after inserting `car`, `cart`, `cat`:

```
root
 └─ c
    └─ a
       ├─ r*          * = is_end
       │  └─ t*
       └─ t*
```

- `search("ca")`: walk c → a succeeds, but `a` has no end marker → `False`.
- `startsWith("ca")`: the walk succeeds → `True`.
- `search("cart")`: c → a → r → t, and `t` is marked → `True`.

[Design Add And Search Words](design-add-and-search-words-data-structure/README.md) adds one rule
(a `.` tries every child) and [Word Search II](word-search-ii/README.md) uses the trie to steer a
board DFS.

## Common mistakes

- Treating "the path exists" as "the word exists" (forgetting `is_end`).
- Using a mutable default argument for `children`, so all nodes share one dict.
- In grid searches: not un-marking visited cells, or reporting the same word twice.
- Creating nodes during a *search* (only `insert` should create them).

## Problems in this category

| Problem | Difficulty | Key trick |
|---|---|---|
| [Implement Trie Prefix Tree](implement-trie-prefix-tree/README.md) | Medium | Dict of children plus an end flag; search needs the flag, prefix doesn't |
| [Design Add And Search Words Data Structure](design-add-and-search-words-data-structure/README.md) | Medium | DFS down the trie; a `.` tries every child |
| [Word Search II](word-search-ii/README.md) | Hard | Trie of all words drives one board DFS per cell; clear found words, prune dead leaves |
