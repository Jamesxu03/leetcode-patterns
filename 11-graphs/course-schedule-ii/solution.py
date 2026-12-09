"""
Course Schedule II | NeetCode 150 | Graphs | Medium | LeetCode #210
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: topological sort with Kahn's algorithm. Count how many prerequisites
each course still has. Courses at 0 can be taken now; taking one lowers the
count of everything that depends on it. If some course never reaches 0, there's a cycle.
Time O(V + E), space O(V + E).
"""
from collections import deque
from typing import List


class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Step 1: build edges pre -> course and count each course's unmet prerequisites
        unlocks = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses
        for course, pre in prerequisites:
            unlocks[pre].append(course)
            indegree[course] += 1
        # Step 2: every course with no prerequisites can be taken right away
        queue = deque(c for c in range(numCourses) if indegree[c] == 0)
        order = []
        while queue:
            # Step 3: take a course and unlock what depended on it
            c = queue.popleft()
            order.append(c)
            for nxt in unlocks[c]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    queue.append(nxt)
        # Step 4: if a cycle blocked some courses, there is no valid order
        return order if len(order) == numCourses else []


def is_valid(n: int, prereqs: List[List[int]], order: List[int]) -> bool:
    if sorted(order) != list(range(n)):
        return False
    pos = {c: i for i, c in enumerate(order)}
    return all(pos[pre] < pos[course] for course, pre in prereqs)


if __name__ == "__main__":
    s = Solution()
    p = [[2, 0], [2, 1], [3, 2], [4, 2], [4, 3]]
    assert s.findOrder(5, p) == [0, 1, 2, 3, 4]
    assert is_valid(5, p, s.findOrder(5, p))
    assert s.findOrder(3, [[0, 1], [1, 2], [2, 0]]) == []          # cycle: impossible
    assert s.findOrder(1, []) == [0]                               # one course, no rules
    p = [[0, 3], [1, 3], [2, 0], [2, 1]]
    assert is_valid(4, p, s.findOrder(4, p))                       # several orders are valid
    assert sorted(s.findOrder(3, [])) == [0, 1, 2]                 # anything goes
    print("all tests passed")
