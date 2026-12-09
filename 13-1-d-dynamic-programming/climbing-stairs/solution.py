"""
Climbing Stairs | NeetCode 150 | 1-D Dynamic Programming | Easy | LeetCode #70
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: the last move onto step i is either a 1-step from i - 1 or a 2-step from i - 2,
so ways(i) = ways(i - 1) + ways(i - 2), the Fibonacci recurrence. Only the last two
values are needed, so two variables replace the whole table.
Time O(n), space O(1).
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        # Step 1: base cases: one way to stand on step 0, one way to reach step 1
        two_back, one_back = 1, 1
        # Step 2: ways(i) = ways(i - 1) + ways(i - 2), keeping only the last two
        for _ in range(2, n + 1):
            two_back, one_back = one_back, one_back + two_back
        # Step 3: one_back now holds ways(n)
        return one_back


if __name__ == "__main__":
    s = Solution()
    assert s.climbStairs(1) == 1     # smallest input
    assert s.climbStairs(2) == 2     # 1+1 or 2
    assert s.climbStairs(3) == 3
    assert s.climbStairs(5) == 8
    assert s.climbStairs(10) == 89
    print("all tests passed")
