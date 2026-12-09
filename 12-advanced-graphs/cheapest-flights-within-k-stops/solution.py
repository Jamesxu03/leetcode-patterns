"""
Cheapest Flights Within K Stops | NeetCode 150 | Advanced Graphs | Medium | LeetCode #787
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: k stops means at most k + 1 flights. Bellman-Ford limited to k + 1 rounds: each
round relaxes every flight once, reading from a COPY of last round's prices so a single
round can only add one more flight to any route.
Time O(k * E), space O(n).
"""
from typing import List


class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        INF = float("inf")
        # Step 1: cheapest known price to each city using 0 flights
        prices = [INF] * n
        prices[src] = 0

        # Step 2: at most k + 1 flights, so do k + 1 rounds
        for _ in range(k + 1):
            # Step 3: relax every flight, reading old prices and writing to a copy
            new_prices = prices[:]
            for u, v, cost in flights:
                if prices[u] != INF and prices[u] + cost < new_prices[v]:
                    new_prices[v] = prices[u] + cost
            prices = new_prices

        # Step 4: still infinite means unreachable within the limit
        return -1 if prices[dst] == INF else int(prices[dst])


if __name__ == "__main__":
    s = Solution()
    routes = [[0, 1, 100], [1, 3, 100], [0, 2, 50], [2, 1, 20], [0, 3, 500]]
    assert s.findCheapestPrice(4, routes, 0, 3, 0) == 500    # only the direct flight
    assert s.findCheapestPrice(4, routes, 0, 3, 1) == 200    # 0 -> 1 -> 3
    assert s.findCheapestPrice(4, routes, 0, 3, 2) == 170    # 0 -> 2 -> 1 -> 3
    assert s.findCheapestPrice(3, [[0, 1, 10]], 0, 2, 5) == -1          # no route at all
    assert s.findCheapestPrice(3, [[0, 1, 5], [1, 2, 5]], 0, 2, 0) == -1  # needs 1 stop
    assert s.findCheapestPrice(3, [[0, 1, 5], [1, 2, 5]], 0, 2, 1) == 10
    print("all tests passed")
