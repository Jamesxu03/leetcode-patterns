"""
Group Anagrams | NeetCode 150 | Arrays & Hashing | Medium | LeetCode #49
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: all anagrams share the same letter counts. Turn each word into a 26-slot count
tuple and use that tuple as a dictionary key; words with the same key go in one group.
Time O(m * n) for m words of average length n, space O(m * n).
"""
from collections import defaultdict
from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Step 1: a map from "letter-count signature" to the words that have it
        groups = defaultdict(list)
        for word in strs:
            # Step 2: build the signature: how many a's, b's, ..., z's
            count = [0] * 26
            for ch in word:
                count[ord(ch) - ord("a")] += 1
            # Step 3: words with the same signature are anagrams, so file them together
            groups[tuple(count)].append(word)
        # Step 4: each bucket is one group
        return list(groups.values())


def normalise(groups: List[List[str]]) -> List[List[str]]:
    """Any order of groups / words is allowed, so sort both before comparing."""
    return sorted(sorted(g) for g in groups)


if __name__ == "__main__":
    s = Solution()
    assert normalise(s.groupAnagrams(["pots", "stop", "cat", "tops", "act", "dog"])) == \
        [["act", "cat"], ["dog"], ["pots", "stop", "tops"]]
    assert normalise(s.groupAnagrams([""])) == [[""]]              # one empty word
    assert normalise(s.groupAnagrams(["z"])) == [["z"]]            # single letter
    assert normalise(s.groupAnagrams(["ab", "ba", "ab"])) == [["ab", "ab", "ba"]]  # duplicates
    assert normalise(s.groupAnagrams(["abc", "def"])) == [["abc"], ["def"]]        # no anagrams
    print("all tests passed")
