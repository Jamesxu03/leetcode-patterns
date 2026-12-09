# Min Cost to Connect All Points

**NeetCode 150** · Advanced Graphs · Medium · LeetCode #1584

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You get some points on a grid. Connecting two points costs their **Manhattan distance**
`|x1 - x2| + |y1 - y2|`. Pick connections so every point can reach every other point (directly
or through others) and the total cost is as small as possible. Return that cost.

```python
def minCostConnectPoints(self, points: List[List[int]]) -> int
```

**Example:** `points = [[0,0],[1,1],[3,0],[3,3]]` → `8`: join (0,0)–(1,1) for 2, (0,0)–(3,0)
for 3, and (3,0)–(3,3) for 3.

## Key idea

"Connect everything as cheaply as possible" is a **minimum spanning tree**. Every pair of points
is a possible edge, so the graph is dense. **Prim's algorithm** grows one tree from point 0 and
keeps attaching the cheapest outside point, found with a min-heap. It is safe to be greedy:
the cheapest edge leaving the current tree is always part of some optimal tree. Trying all
subsets of edges is hopeless (2^(n²)).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Start the tree at point 0:** heap = `[(0, 0)]`, `in_tree` empty, `total = 0`.
2. **Take the cheapest edge to a new point:** pop `(cost, i)`. If `i` is already in the tree,
   skip it (stale entry). Otherwise add it and `total += cost`.
3. **Offer edges from the new point:** push `(distance(i, j), j)` for every `j` not yet in the tree.

Stop once all `n` points are in the tree.

## Visual

The chosen tree for the example (edge labels are costs):

```mermaid
flowchart LR
    P0["point 0 at (0,0)"] -->|"2"| P1["point 1 at (1,1)"]
    P0 -->|"3"| P2["point 2 at (3,0)"]
    P2 -->|"3"| P3["point 3 at (3,3)"]
```

```
y
3 .  .  .  P3
2 .  .  .  |
1 .  P1 .  |
0 P0-------P2
  0  1  2  3   x
```

Trace of Prim's:

| Step | Popped `(cost, i)` | In tree after | `total` | New heap entries |
|---|---|---|---|---|
| 1 | (0, 0) | {0} | 0 | (2,1) (3,2) (6,3) |
| 2 | (2, 1) | {0, 1} | 2 | (3,2) (4,3) |
| 3 | (3, 2) | {0, 1, 2} | 5 | (3,3) |
| 4 | (3, 2) | stale, skip | 5 | none |
| 5 | (3, 3) | {0, 1, 2, 3} | **8** | none (done) |

## Complexity

- **Time:** O(n² log n). Each of the n points pushes up to n edges, each push/pop is O(log n²) = O(log n).
- **Space:** O(n²). The heap can hold that many edges.

Kruskal's (sort all n² edges, join with Union-Find) is also O(n² log n). A heap-free Prim's with
a plain `dist` array gets O(n²) time and O(n) space.

## Common mistakes

- Using straight-line (Euclidean) distance instead of Manhattan.
- Adding the cost when a point is **pushed** instead of when it is **popped** and new.
- Not skipping stale heap entries, which counts a point twice.
- Looping `while heap` instead of `while len(in_tree) < n`, which does extra useless pops.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [min-cost-to-connect-all-points](https://leetcode.com/problems/min-cost-to-connect-all-points/)
