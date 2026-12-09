"""
Plus One | NeetCode 150 | Math & Geometry | Easy | LeetCode #66
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: add 1 from the last digit like on paper. A 9 becomes 0 and carries left; any
other digit just goes up by one and we stop. If every digit was 9, put a 1 in front.
Time O(n), space O(1) extra (O(n) only in the all-9s case).
"""
from typing import List


class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        # Step 1: walk from the last digit to the first
        for i in range(len(digits) - 1, -1, -1):
            # Step 2: a digit below 9 absorbs the +1, so we are done
            if digits[i] < 9:
                digits[i] += 1
                return digits
            # Step 3: a 9 becomes 0 and the carry moves one place left
            digits[i] = 0
        # Step 4: every digit was 9, so the number grows by one digit
        return [1] + digits


if __name__ == "__main__":
    s = Solution()
    assert s.plusOne([4, 5, 6]) == [4, 5, 7]
    assert s.plusOne([2, 9, 9]) == [3, 0, 0]       # carry through two 9s
    assert s.plusOne([9, 9]) == [1, 0, 0]          # all 9s: one more digit
    assert s.plusOne([0]) == [1]
    assert s.plusOne([9]) == [1, 0]
    print("all tests passed")
