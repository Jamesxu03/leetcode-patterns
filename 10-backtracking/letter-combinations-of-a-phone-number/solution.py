"""
Letter Combinations of a Phone Number | NeetCode 150 | Backtracking | Medium | LeetCode #17
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: one recursion level per digit. At level i, try each letter that digit
maps to, append it, and move to the next digit. When the string is as long as
the input, it is a finished combination.
Time O(n * 4^n) (up to 4 letters per digit, n to build each string), space O(n).
"""
from typing import List


class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Step 1: the keypad map, and the empty-input special case
        keypad = {
            "2": "abc", "3": "def", "4": "ghi", "5": "jkl",
            "6": "mno", "7": "pqrs", "8": "tuv", "9": "wxyz",
        }
        if not digits:
            return []
        res = []

        def dfs(i: int, cur: str) -> None:
            # Step 2: base case - one letter chosen for every digit
            if i == len(digits):
                res.append(cur)
                return
            # Step 3: branch on every letter of the current digit
            for ch in keypad[digits[i]]:
                dfs(i + 1, cur + ch)

        dfs(0, "")
        return res


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.letterCombinations("26")) == ["am", "an", "ao", "bm", "bn", "bo", "cm", "cn", "co"]
    assert s.letterCombinations("") == []                     # no digits -> no combinations
    assert s.letterCombinations("8") == ["t", "u", "v"]       # one digit
    assert len(s.letterCombinations("79")) == 16              # 4 * 4 letters
    assert len(s.letterCombinations("2345")) == 81            # 3^4
    print("all tests passed")
