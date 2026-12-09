"""
Reconstruct Itinerary | NeetCode 150 | Advanced Graphs | Hard | LeetCode #332
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: we need a path that uses every ticket exactly once (an Eulerian path) starting at
JFK. Hierholzer's algorithm: walk greedily to the alphabetically smallest airport, and
when an airport has no tickets left, it is finished and goes on the END of the route.
Time O(E log E) for sorting, space O(E).
"""
from collections import defaultdict
from typing import List


class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Step 1: adjacency lists sorted in reverse, so pop() gives the smallest airport
        adj = defaultdict(list)
        for src, dst in sorted(tickets, reverse=True):
            adj[src].append(dst)

        # Step 2: walk forward with a stack, using up one ticket per move
        route = []
        stack = ["JFK"]
        while stack:
            top = stack[-1]
            if adj[top]:
                stack.append(adj[top].pop())
            else:
                # Step 3: no tickets left here, so this airport is finished
                route.append(stack.pop())

        # Step 4: airports were finished last-to-first, so reverse
        return route[::-1]


if __name__ == "__main__":
    s = Solution()
    assert s.findItinerary([["JFK", "ORD"]]) == ["JFK", "ORD"]
    assert s.findItinerary([["JFK", "BOS"], ["BOS", "LAX"]]) == ["JFK", "BOS", "LAX"]
    # smallest-first would get stuck at AAA, so AAA must come last
    assert s.findItinerary([["JFK", "AAA"], ["JFK", "BBB"], ["BBB", "JFK"]]) == [
        "JFK", "BBB", "JFK", "AAA"]
    assert s.findItinerary([["JFK", "SEA"], ["JFK", "ATL"], ["SEA", "JFK"], ["ATL", "JFK"]]) == [
        "JFK", "ATL", "JFK", "SEA", "JFK"]
    # the same ticket twice
    assert s.findItinerary([["JFK", "MIA"], ["MIA", "JFK"], ["JFK", "MIA"]]) == [
        "JFK", "MIA", "JFK", "MIA"]
    print("all tests passed")
