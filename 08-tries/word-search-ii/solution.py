"""
Word Search II | NeetCode 150 | Tries | Hard | LeetCode #212
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: put all the words in a trie, then run ONE backtracking DFS per board cell that
walks the board and the trie together. A path stops as soon as its letters are not a
prefix of any word, and every word is found in the same search. Found words are cleared
and dead trie branches are pruned so later searches get cheaper.
Time O(R * C * 4 * 3^(L-1)) in the worst case (L = longest word), space O(total letters in words).
"""
from typing import Dict, List, Optional


class TrieNode:
    def __init__(self) -> None:
        self.children: Dict[str, "TrieNode"] = {}
        self.word: Optional[str] = None  # the full word that ends here, if any


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Step 1: build a trie of all words, storing each word on its last node
        root = TrieNode()
        for w in words:
            node = root
            for ch in w:
                node = node.children.setdefault(ch, TrieNode())
            node.word = w

        rows, cols = len(board), len(board[0])
        found: List[str] = []

        def dfs(r: int, c: int, parent: TrieNode) -> None:
            # Step 2: step into the trie node for this cell's letter
            ch = board[r][c]
            node = parent.children[ch]
            # Step 3: a word ends here: record it once, then forget it (no duplicates)
            if node.word is not None:
                found.append(node.word)
                node.word = None
            # Step 4: mark the cell used, and explore neighbours that continue a trie path
            board[r][c] = "#"
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] in node.children:
                    dfs(nr, nc, node)
            # Step 5: restore the cell, and prune a trie branch that has nothing left to find
            board[r][c] = ch
            if not node.children and node.word is None:
                del parent.children[ch]

        # Step 6: start a search from every cell whose letter begins some word
        for r in range(rows):
            for c in range(cols):
                if board[r][c] in root.children:
                    dfs(r, c, root)
        return found


if __name__ == "__main__":
    s = Solution()
    grid = [["c", "a", "t"],
            ["o", "r", "e"],
            ["d", "o", "g"]]
    words = ["cat", "core", "dog", "cart", "toe", "rod"]
    assert sorted(s.findWords(grid, words)) == ["cat", "core", "dog", "rod"]
    assert grid[1] == ["o", "r", "e"]                                     # board restored
    assert s.findWords([["a"]], ["a", "b"]) == ["a"]                      # single cell
    assert s.findWords([["a", "b"]], ["aba"]) == []                       # can't reuse a cell
    assert s.findWords([["a", "a"]], ["aa"]) == ["aa"]                    # two paths, reported once
    assert sorted(s.findWords([["o", "a"], ["t", "e"]], ["oa", "oae"])) == ["oa", "oae"]  # word inside a word
    print("all tests passed")
