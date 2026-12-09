"""
Word Ladder | NeetCode 150 | Graphs | Hard | LeetCode #127
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: words are nodes, and two words are linked if they differ in one letter.
The shortest ladder is a BFS. To find neighbours fast, group words by
"patterns" with one letter blanked out (cot -> *ot, c*t, co*): words sharing a pattern are linked.
Time O(M^2 * N) (N words of length M), space O(M^2 * N) for the pattern map.
"""
from collections import defaultdict, deque
from typing import List


class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # Step 1: no ladder is possible if the target word is not allowed
        if endWord not in wordList:
            return 0
        # Step 2: bucket every word under each of its one-letter-blank patterns
        buckets = defaultdict(list)
        for word in wordList + [beginWord]:
            for i in range(len(word)):
                buckets[word[:i] + "*" + word[i + 1:]].append(word)
        # Step 3: BFS level by level; the level number is the ladder length so far
        seen = {beginWord}
        queue = deque([beginWord])
        length = 1
        while queue:
            for _ in range(len(queue)):
                word = queue.popleft()
                if word == endWord:
                    return length
                # Step 4: neighbours are the other words in the same buckets
                for i in range(len(word)):
                    for nb in buckets[word[:i] + "*" + word[i + 1:]]:
                        if nb not in seen:
                            seen.add(nb)
                            queue.append(nb)
            length += 1
        # Step 5: BFS ran out of words without reaching endWord
        return 0


if __name__ == "__main__":
    s = Solution()
    assert s.ladderLength("cat", "dog", ["cot", "cog", "dog", "cut"]) == 4
    assert s.ladderLength("cat", "dog", ["cot", "cog"]) == 0             # endWord missing
    assert s.ladderLength("cat", "cot", ["cot"]) == 2                    # one change
    assert s.ladderLength("abc", "xyz", ["xyz", "abz", "ayz"]) == 4      # abc-abz-ayz-xyz
    assert s.ladderLength("aaa", "bbb", ["bbb", "ccc"]) == 0             # no route
    print("all tests passed")
