"""
Design Add And Search Words Data Structure | NeetCode 150 | Tries | Medium | LeetCode #211
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: store words in a trie. Searching a pattern is a DFS down the trie: a normal
letter follows its one child, while a '.' wildcard tries every child and succeeds if
any branch reaches the end of the pattern on a node that ends a word.
Time O(L) to add; search is O(L) without dots and up to O(26^d * L) with d dots in the
worst case (bounded by the trie size). Space O(total letters stored).
"""
from typing import Dict


class TrieNode:
    def __init__(self) -> None:
        # Step 1: children by letter, plus a flag for "a word ends here"
        self.children: Dict[str, "TrieNode"] = {}
        self.is_end = False


class WordDictionary:
    def __init__(self) -> None:
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        # Step 2: normal trie insert: walk, create missing nodes, mark the end
        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.is_end = True

    def search(self, word: str) -> bool:
        def dfs(i: int, node: TrieNode) -> bool:
            # Step 3: whole pattern matched; it only counts if a word ends here
            if i == len(word):
                return node.is_end
            ch = word[i]
            # Step 4: a dot can be any letter, so try every child
            if ch == ".":
                for child in node.children.values():
                    if dfs(i + 1, child):
                        return True
                return False
            # Step 5: a normal letter has only one way to go
            if ch not in node.children:
                return False
            return dfs(i + 1, node.children[ch])

        return dfs(0, self.root)


if __name__ == "__main__":
    d = WordDictionary()
    for w in ["pen", "pin", "pine", "pit"]:
        d.addWord(w)
    assert d.search("..t") is True      # p, i, t after the e branch fails
    assert d.search("p.n") is True      # pen or pin
    assert d.search("p.ne") is True     # pine
    assert d.search("pi") is False      # prefix only
    assert d.search("p.x") is False
    assert d.search("....") is True     # pine is the only 4-letter word
    assert d.search(".....") is False   # nothing that long
    assert d.search("pen") is True      # no dots at all
    print("all tests passed")
