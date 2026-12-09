"""
Median of Two Sorted Arrays | NeetCode 150 | Binary Search | Hard | LeetCode #4
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the median splits the merged list into a left half and a right half. Binary
search how many of the left-half elements come from the shorter array A (the rest
come from B), until every left element is <= every right element.
Time O(log(min(m, n))), space O(1).
"""
from typing import List


class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Step 1: binary search over the shorter array
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A
        total = len(A) + len(B)
        half = total // 2          # size of the left half
        inf = float("inf")

        l, r = 0, len(A)           # i = how many elements of A go to the left half
        while True:
            # Step 2: take i from A and the remaining half - i from B
            i = (l + r) // 2
            j = half - i
            a_left = A[i - 1] if i > 0 else -inf
            a_right = A[i] if i < len(A) else inf
            b_left = B[j - 1] if j > 0 else -inf
            b_right = B[j] if j < len(B) else inf

            # Step 3: a valid split has every left element <= every right element
            if a_left <= b_right and b_left <= a_right:
                # Step 4: the median comes from the values touching the cut
                if total % 2:
                    return float(min(a_right, b_right))
                return (max(a_left, b_left) + min(a_right, b_right)) / 2
            # Step 5: too many from A -> take fewer; too few -> take more
            if a_left > b_right:
                r = i - 1
            else:
                l = i + 1


if __name__ == "__main__":
    s = Solution()
    assert s.findMedianSortedArrays([1, 4, 9], [2, 3, 7, 10, 12]) == 5.5   # even total
    assert s.findMedianSortedArrays([5], [1, 2, 3, 4]) == 3.0               # odd total
    assert s.findMedianSortedArrays([], [7]) == 7.0                         # one array empty
    assert s.findMedianSortedArrays([10, 20], [30, 40, 50, 60]) == 35.0     # no overlap
    assert s.findMedianSortedArrays([2, 2], [2, 2]) == 2.0                  # duplicates
    assert s.findMedianSortedArrays([1, 3, 5, 7], [2]) == 3.0               # longer array first
    print("all tests passed")
