# Cheapest Flights Within K Stops

**NeetCode 150** · Advanced Graphs · Medium · LeetCode #787

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

There are `n` cities and one-way flights `[from, to, price]`. Find the cheapest way to get from
`src` to `dst` if you may change planes at most `k` times (at most `k` cities in between).
Return `-1` if no such route exists.

```python
def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int
```

**Example:** flights `[[0,1,100],[1,3,100],[0,2,50],[2,1,20],[0,3,500]]`, `src = 0`, `dst = 3`, `k = 2`
→ `170` via 0 → 2 → 1 → 3. With `k = 1` the answer is `200` (0 → 1 → 3); with `k = 0` it is `500`.

## Key idea

`k` stops means **at most k + 1 flights**. Bellman-Ford naturally counts edges: after round `r`,
`prices[v]` is the cheapest cost using at most `r` flights. So run exactly `k + 1` rounds. The
trick is to read from **last round's prices** and write into a copy; otherwise one round could
chain several flights together and break the limit. Plain Dijkstra can't be used as-is, because
the cheapest route to a middle city may use too many stops.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Prices with 0 flights:** `prices[src] = 0`, everything else infinity.
2. **Do k + 1 rounds:** one round per allowed flight.
3. **Relax from a copy:** `new_prices = prices[:]`. For each flight `u → v` with cost `c`, if
   `prices[u] + c < new_prices[v]`, update `new_prices[v]`. Then `prices = new_prices`.
4. **Answer:** `prices[dst]`, or `-1` if it is still infinity.

## Visual

The example flights:

```mermaid
flowchart LR
    C0["city 0 (src)"] -->|"100"| C1["city 1"]
    C0 -->|"50"| C2["city 2"]
    C0 -->|"500"| C3["city 3 (dst)"]
    C2 -->|"20"| C1
    C1 -->|"100"| C3
```

Trace with `k = 2` (3 rounds). Each row is `prices` after that round:

| After round | Max flights | city 0 | city 1 | city 2 | city 3 | What changed |
|---|---|---|---|---|---|---|
| start | 0 | 0 | ∞ | ∞ | ∞ | |
| 1 | 1 | 0 | 100 | 50 | 500 | direct flights from 0 |
| 2 | 2 | 0 | 70 | 50 | 200 | 0→2→1 = 70; 0→1→3 = 200 |
| 3 | 3 | 0 | 70 | 50 | **170** | 0→2→1→3 = 170 |

In round 2, the update to city 3 uses the **old** price of city 1 (100), not the new 70. That is
exactly what keeps "2 flights" honest.

## Complexity

- **Time:** O((k + 1) · E). Each round scans every flight.
- **Space:** O(n). Two price arrays.

Brute force DFS over every route with at most k + 1 flights is exponential in k.

## Common mistakes

- Updating `prices` in place: a single round can then use 2+ flights and the stop limit breaks.
- Running `k` rounds instead of `k + 1` (k stops = k + 1 flights).
- Using standard Dijkstra with a visited set: it throws away a pricier path that has fewer stops.
- Relaxing from cities whose price is still infinity.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [cheapest-flights-within-k-stops](https://leetcode.com/problems/cheapest-flights-within-k-stops/)
