"""
Palindrome Partitioning | NeetCode 150 | Backtracking | Medium | LeetCode #131
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: from position i, choose where the next piece ends (j = i, i + 1, ...).
Only continue if s[i..j] reads the same both ways; then cut it off and
partition the rest from j + 1. Reaching the end of the string = one answer.
Time O(n * 2^n), space O(n) for the recursion and current list (plus the output).
"""
from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # Step 1: answer list and the pieces cut so far on this path
        res = []
        part = []

        def is_pal(lo: int, hi: int) -> bool:
            while lo < hi:
                if s[lo] != s[hi]:
                    return False
                lo, hi = lo + 1, hi - 1
            return True

        def dfs(i: int) -> None:
            # Step 2: base case - the whole string is cut into palindromes
            if i == len(s):
                res.append(part.copy())
                return
            for j in range(i, len(s)):
                # Step 3: only cut here if the piece s[i..j] is a palindrome
                if is_pal(i, j):
                    # Step 4: choose the piece, partition the rest, then undo
                    part.append(s[i:j + 1])
                    dfs(j + 1)
                    part.pop()

        dfs(0)
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.partition("abb")) == [["a", "b", "b"], ["a", "bb"]]
    assert sol.partition("z") == [["z"]]                                   # single char
    assert sorted(sol.partition("noon")) == [["n", "o", "o", "n"], ["n", "oo", "n"], ["noon"]]
    assert sol.partition("abc") == [["a", "b", "c"]]                       # only single letters
    assert len(sol.partition("aaaa")) == 8                                 # 2^(4-1) ways to cut
    print("all tests passed")
