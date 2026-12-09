"""
Walls And Gates | NeetCode 150 | Graphs | Medium | LeetCode #286
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: multi-source BFS. Put every gate (0) in the queue at once and expand in
rings: the first time BFS reaches an empty room is by the shortest route from
the nearest gate, so we write that distance and never touch the room again.
Time O(m * n), space O(m * n) for the queue.
(NeetCode lists this premium problem as "Islands and Treasure": same grid, same method.)
"""
from collections import deque
from typing import List

INF = 2147483647


class Solution:
    def wallsAndGates(self, rooms: List[List[int]]) -> None:
        """Fill each empty room (INF) in place with the distance to its nearest gate."""
        if not rooms:
            return
        rows, cols = len(rooms), len(rooms[0])
        # Step 1: start the BFS from every gate at the same time
        queue = deque()
        for r in range(rows):
            for c in range(cols):
                if rooms[r][c] == 0:
                    queue.append((r, c))
        # Step 2: pop a cell and look at its 4 neighbours
        while queue:
            r, c = queue.popleft()
            for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nr, nc = r + dr, c + dc
                # Step 3: only unvisited empty rooms get a distance (walls and gates never change)
                if 0 <= nr < rows and 0 <= nc < cols and rooms[nr][nc] == INF:
                    rooms[nr][nc] = rooms[r][c] + 1
                    queue.append((nr, nc))

    # NeetCode's name for the same problem
    islandsAndTreasure = wallsAndGates


if __name__ == "__main__":
    s = Solution()
    g = [[INF, -1, 0],
         [INF, INF, INF],
         [0, -1, INF]]
    s.wallsAndGates(g)
    assert g == [[2, -1, 0],
                 [1, 2, 1],
                 [0, -1, 2]]
    g = [[0, INF, INF, INF]]                       # one row, distances grow
    s.wallsAndGates(g)
    assert g == [[0, 1, 2, 3]]
    g = [[INF, -1], [-1, 0]]                       # room walled off stays INF
    s.wallsAndGates(g)
    assert g == [[INF, -1], [-1, 0]]
    g = [[INF, INF], [INF, INF]]                   # no gates at all
    s.islandsAndTreasure(g)
    assert g == [[INF, INF], [INF, INF]]
    print("all tests passed")
