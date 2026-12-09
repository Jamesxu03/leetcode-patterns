"""
Partition Labels | NeetCode 150 | Greedy | Medium | LeetCode #763
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: record the last index of every letter. Walk the string while stretching the current
part's end to the last index of each letter we meet. When the position reaches that end,
no letter inside the part appears later, so cut there.
Time O(n), space O(1) (at most 26 letters).
"""
from typing import List


class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        # Step 1: last position of every letter
        last = {ch: i for i, ch in enumerate(s)}
        sizes = []
        size = 0
        end = 0
        for i, ch in enumerate(s):
            # Step 2: grow the current part, and stretch its end to cover ch's last copy
            size += 1
            end = max(end, last[ch])
            # Step 3: reached the end: everything inside is self-contained, so cut
            if i == end:
                sizes.append(size)
                size = 0
        return sizes


if __name__ == "__main__":
    s = Solution()
    assert s.partitionLabels("abacdcd") == [3, 4]        # "aba" | "cdcd"
    assert s.partitionLabels("z") == [1]                 # single letter
    assert s.partitionLabels("abc") == [1, 1, 1]         # all distinct: cut everywhere
    assert s.partitionLabels("abca") == [4]              # first and last letter tie it all together
    assert s.partitionLabels("xxyzzy") == [2, 4]
    print("all tests passed")
