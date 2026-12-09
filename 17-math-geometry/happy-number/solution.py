"""
Happy Number | NeetCode 150 | Math & Geometry | Easy | LeetCode #202
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: repeatedly replacing n by the sum of its squared digits either reaches 1 or
falls into a loop. Detect the loop with slow and fast pointers (Floyd), so no set
of seen numbers is needed.
Time O(log n) per step and a bounded number of steps, space O(1).
"""


class Solution:
    def isHappy(self, n: int) -> bool:
        # Step 1: helper - sum of the squares of the digits
        def next_num(x: int) -> int:
            total = 0
            while x > 0:
                x, d = divmod(x, 10)
                total += d * d
            return total

        # Step 2: slow moves one step, fast moves two steps
        slow, fast = n, next_num(n)
        while fast != 1 and slow != fast:
            slow = next_num(slow)
            fast = next_num(next_num(fast))
        # Step 3: fast reached 1 means happy; meeting anywhere else means a loop
        return fast == 1


if __name__ == "__main__":
    s = Solution()
    assert s.isHappy(1) is True          # already 1
    assert s.isHappy(7) is True          # 7 -> 49 -> 97 -> 130 -> 10 -> 1
    assert s.isHappy(13) is True         # 13 -> 10 -> 1
    assert s.isHappy(4) is False         # 4 is inside the unhappy loop
    assert s.isHappy(20) is False
    assert s.isHappy(100) is True
    print("all tests passed")
