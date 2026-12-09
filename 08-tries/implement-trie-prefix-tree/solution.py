"""
Implement Trie Prefix Tree | NeetCode 150 | Tries | Medium | LeetCode #208
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: a trie stores words letter by letter along paths from a shared root. Each node
maps a character to a child node and has a flag saying "a word ends here". Words with
the same prefix share the same first nodes, so prefix checks just follow the path.
Time O(L) per operation (L = length of the word or prefix), space O(total letters stored).
"""
from typing import Dict, Optional


class TrieNode:
    def __init__(self) -> None:
        # Step 1: each node has children by letter, and a flag for "a word ends here"
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end = False


class Trie:
    def __init__(self) -> None:
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        # Step 2: walk down letter by letter, creating missing nodes
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        # Step 3: mark the last node as the end of a full word
        node.is_end = True

    def _walk(self, s: str) -> Optional[TrieNode]:
        # Step 4: follow the path for s; None if some letter is missing
        node = self.root
        for ch in s:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        # Step 5: a whole word needs the path AND the end flag ...
        node = self._walk(word)
        return node is not None and node.is_end

    def startsWith(self, prefix: str) -> bool:
        # ... while a prefix only needs the path to exist
        return self._walk(prefix) is not None


if __name__ == "__main__":
    t = Trie()
    for w in ["car", "cart", "cat"]:
        t.insert(w)
    assert t.search("car") is True
    assert t.search("cart") is True
    assert t.search("ca") is False          # only a prefix, no word ends there
    assert t.startsWith("ca") is True
    assert t.search("carts") is False       # longer than anything stored
    assert t.startsWith("dog") is False     # first letter missing
    t.insert("ca")
    assert t.search("ca") is True           # now it is a word too
    assert t.startsWith("") is True         # empty prefix matches everything
    print("all tests passed")
