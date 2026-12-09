"""
3Sum | NeetCode 150 | Two Pointers | Medium | LeetCode #15
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: sort the list. Fix the first number a = nums[i], then find pairs to the right of i
that sum to -a with the Two Sum II two-pointer sweep. Skip repeated values for a and for
the left pointer so each triplet is reported once.
Time O(n^2), space O(1) extra (ignoring the sort and the output).
"""
from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        # Step 1: sort so we can use two pointers and skip duplicates easily
        nums.sort()
        for i, a in enumerate(nums):
            # Step 2: a positive first number can't be part of a zero sum (everything after is bigger)
            if a > 0:
                break
            # Step 3: skip a value of a we've already used as the first number
            if i > 0 and a == nums[i - 1]:
                continue
            # Step 4: two-pointer search for pairs summing to -a in nums[i+1:]
            l, r = i + 1, len(nums) - 1
            while l < r:
                total = a + nums[l] + nums[r]
                if total > 0:
                    r -= 1
                elif total < 0:
                    l += 1
                else:
                    # Step 5: record the triplet, move on, and skip repeated left values
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while l < r and nums[l] == nums[l - 1]:
                        l += 1
        return res


def normalise(triplets: List[List[int]]) -> List[List[int]]:
    """Any order of triplets is allowed, so sort before comparing."""
    return sorted(sorted(t) for t in triplets)


if __name__ == "__main__":
    s = Solution()
    assert normalise(s.threeSum([3, -2, 1, 0, -1, -2])) == [[-2, -1, 3], [-1, 0, 1]]
    assert s.threeSum([0, 0, 0, 0]) == [[0, 0, 0]]             # one triplet, many duplicates
    assert s.threeSum([1, 2, -1]) == []                        # no triplet
    assert s.threeSum([0, 0]) == []                            # fewer than three numbers
    assert normalise(s.threeSum([-4, 2, 2, 2, -1, -1, 2])) == [[-4, 2, 2], [-1, -1, 2]]
    print("all tests passed")
