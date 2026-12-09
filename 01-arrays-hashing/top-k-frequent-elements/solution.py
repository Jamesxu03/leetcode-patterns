"""
Top K Frequent Elements | NeetCode 150 | Arrays & Hashing | Medium | LeetCode #347
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: count each value, then drop each value into a bucket indexed by its count
(bucket sort). A count can be at most n, so there are n + 1 buckets. Walk the buckets
from the highest count down and collect values until we have k of them.
Time O(n), space O(n).
"""
from typing import List


class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Step 1: count how often each value appears
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1
        # Step 2: bucket the values by frequency: buckets[f] = values seen f times
        buckets = [[] for _ in range(len(nums) + 1)]
        for x, f in count.items():
            buckets[f].append(x)
        # Step 3: walk from the highest frequency down, collecting k values
        result = []
        for f in range(len(buckets) - 1, 0, -1):
            for x in buckets[f]:
                result.append(x)
                if len(result) == k:
                    return result
        return result


if __name__ == "__main__":
    s = Solution()
    assert sorted(s.topKFrequent([4, 7, 4, 1, 7, 4, 9], 2)) == [4, 7]
    assert s.topKFrequent([9], 1) == [9]                          # single value
    assert sorted(s.topKFrequent([4, 4, -1, -1, -1, 6], 1)) == [-1]  # negatives
    assert sorted(s.topKFrequent([3, 1, 2], 3)) == [1, 2, 3]      # k equals number of distinct values
    assert sorted(s.topKFrequent([7, 7, 7, 7], 1)) == [7]         # all the same
    print("all tests passed")
