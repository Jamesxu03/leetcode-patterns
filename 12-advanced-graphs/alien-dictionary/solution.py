"""
Alien Dictionary | NeetCode 150 | Advanced Graphs | Hard | LeetCode #269
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: each pair of neighbouring words tells us one rule at their first differing letter
("x comes before y"). Those rules form a directed graph over the letters, and a valid
alphabet is a topological order of it (Kahn's BFS). A cycle, or a word listed before its
own prefix, means no valid order exists, so return "".
Time O(C) where C is the total number of characters, space O(U + rules) for U letters.
"""
from collections import deque
from typing import List


class Solution:
    # NeetCode's premium version calls this foreignDictionary; LeetCode calls it alienOrder.
    def foreignDictionary(self, words: List[str]) -> str:
        # Step 1: every letter that appears is a node with no rules yet
        adj = {ch: set() for w in words for ch in w}
        indeg = {ch: 0 for ch in adj}

        # Step 2: compare neighbouring words; the first differing letter gives one rule
        for a, b in zip(words, words[1:]):
            min_len = min(len(a), len(b))
            if len(a) > len(b) and a[:min_len] == b[:min_len]:
                return ""  # a longer word listed before its own prefix is impossible
            for i in range(min_len):
                if a[i] != b[i]:
                    if b[i] not in adj[a[i]]:
                        adj[a[i]].add(b[i])
                        indeg[b[i]] += 1
                    break  # later letters tell us nothing

        # Step 3: Kahn's BFS: output letters once nothing must come before them
        queue = deque(ch for ch in indeg if indeg[ch] == 0)
        order = []
        while queue:
            ch = queue.popleft()
            order.append(ch)
            for nxt in adj[ch]:
                indeg[nxt] -= 1
                if indeg[nxt] == 0:
                    queue.append(nxt)

        # Step 4: letters never output are stuck in a cycle
        if len(order) < len(indeg):
            return ""
        return "".join(order)

    alienOrder = foreignDictionary


def is_valid_order(words: List[str], order: str) -> bool:
    """True if order uses each letter of words exactly once and words are sorted by it."""
    letters = {ch for w in words for ch in w}
    if len(order) != len(letters) or set(order) != letters:
        return False
    rank = {ch: i for i, ch in enumerate(order)}
    keys = [[rank[ch] for ch in w] for w in words]
    return all(keys[i] <= keys[i + 1] for i in range(len(keys) - 1))


if __name__ == "__main__":
    s = Solution()
    assert s.foreignDictionary(["tk", "tm", "kt", "mm"]) == "tkm"        # only one valid order
    words = ["wq", "we", "qe", "eq", "er"]                               # e and r can swap
    assert is_valid_order(words, s.foreignDictionary(words))
    assert is_valid_order(["zyx"], s.foreignDictionary(["zyx"]))         # one word: any order
    assert is_valid_order(["ab", "ab"], s.alienOrder(["ab", "ab"]))      # duplicates give no rule
    assert s.foreignDictionary(["bca", "bcd", "ad", "aa"]) == ""         # a before d and d before a
    assert s.foreignDictionary(["abc", "ab"]) == ""                      # prefix listed second
    print("all tests passed")
