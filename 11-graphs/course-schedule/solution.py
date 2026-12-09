"""
Course Schedule | NeetCode 150 | Graphs | Medium | LeetCode #207
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: courses are nodes, prerequisites are directed edges. You can finish
everything exactly when the graph has no cycle. DFS with three states finds a
cycle: meeting a node that is still "on the current path" means we looped back.
Time O(V + E), space O(V + E) for the graph, states and recursion.
"""
import sys
from typing import List

sys.setrecursionlimit(10000)  # a prerequisite chain can be up to numCourses long


class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Step 1: map each course to the courses it needs first
        needs = {c: [] for c in range(numCourses)}
        for course, pre in prerequisites:
            needs[course].append(pre)
        # 0 = not visited, 1 = on the current DFS path, 2 = known to be finishable
        state = [0] * numCourses

        def dfs(c: int) -> bool:
            # Step 2: back on the current path = cycle; already cleared = fine
            if state[c] == 1:
                return False
            if state[c] == 2:
                return True
            # Step 3: mark as on the path and check every prerequisite
            state[c] = 1
            for pre in needs[c]:
                if not dfs(pre):
                    return False
            # Step 4: all prerequisites are fine, so this course is too
            state[c] = 2
            return True

        # Step 5: start a DFS from every course (the graph may be in pieces)
        return all(dfs(c) for c in range(numCourses))


if __name__ == "__main__":
    s = Solution()
    assert s.canFinish(4, [[1, 0], [2, 1], [3, 2], [1, 3]]) is False   # 1 -> 3 -> 2 -> 1 loop
    assert s.canFinish(4, [[1, 0], [2, 1], [3, 2]]) is True            # simple chain
    assert s.canFinish(3, []) is True                                  # no rules at all
    assert s.canFinish(2, [[0, 0]]) is False                           # course needs itself
    assert s.canFinish(5, [[1, 0], [2, 0], [3, 1], [3, 2], [4, 3]]) is True  # diamond, no cycle
    assert s.canFinish(2000, [[i + 1, i] for i in range(1999)]) is True      # long chain
    print("all tests passed")
