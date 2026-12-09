"""
Network Delay Time | NeetCode 150 | Advanced Graphs | Medium | LeetCode #743
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: Dijkstra from node k. A min-heap always hands us the closest node not yet
settled, and once a node is popped its arrival time is final. The answer is the
largest arrival time, or -1 if some node was never reached.
Time O(E log E), space O(V + E).
"""
import heapq
from collections import defaultdict
from typing import List


class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Step 1: build the adjacency list u -> [(v, w)]
        adj = defaultdict(list)
        for u, v, w in times:
            adj[u].append((v, w))

        # Step 2: pop the closest unsettled node from a min-heap of (time, node)
        heap = [(0, k)]
        settled = {}
        while heap:
            t, node = heapq.heappop(heap)
            if node in settled:
                continue  # already reached by a faster path
            settled[node] = t
            # Step 3: push each neighbour with the time to reach it through this node
            for nxt, w in adj[node]:
                if nxt not in settled:
                    heapq.heappush(heap, (t + w, nxt))

        # Step 4: if every node was reached, the slowest arrival is the answer
        if len(settled) < n:
            return -1
        return max(settled.values())


if __name__ == "__main__":
    s = Solution()
    assert s.networkDelayTime([[1, 2, 4], [1, 3, 1], [3, 2, 2], [2, 4, 1]], 4, 1) == 4
    assert s.networkDelayTime([], 1, 1) == 0                         # only the start node
    assert s.networkDelayTime([[1, 2, 3]], 3, 1) == -1               # node 3 unreachable
    assert s.networkDelayTime([[2, 1, 5]], 2, 1) == -1               # edges are one-way
    assert s.networkDelayTime([[1, 2, 1], [2, 3, 1], [1, 3, 5]], 3, 1) == 2  # detour is faster
    print("all tests passed")
