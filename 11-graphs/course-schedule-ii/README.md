# Course Schedule II

**NeetCode 150** · Graphs · Medium · LeetCode #210

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Same set-up as Course Schedule: `numCourses` courses and pairs `[a, b]` meaning "take `b` before
`a`". This time return an actual order in which you could take all the courses. Any valid order
is accepted; if no order exists (there's a cycle), return an empty list.

```python
def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]
```

**Example:** `numCourses = 5`, `prerequisites = [[2, 0], [2, 1], [3, 2], [4, 2], [4, 3]]` →
`[0, 1, 2, 3, 4]` (`[1, 0, 2, 3, 4]` would also be fine).

## Key idea

This is a **topological sort**. Kahn's algorithm keeps, for every course, the number of
prerequisites not yet taken (its *in-degree*). Any course at 0 can be taken now; taking it lowers
the count of every course it unlocks, which may drop them to 0 in turn. If the process stalls
before every course is taken, the leftover courses are stuck in a cycle. Repeatedly scanning all
courses for one that's ready would be O(V²).

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Build edges and in-degrees:** `unlocks[pre]` gets `course`, and `indegree[course] += 1`.
2. **Start with the free courses:** queue every course with in-degree 0.
3. **Take and unlock:** pop a course, append it to `order`, decrement the in-degree of each course
   it unlocks, and queue any that reach 0.
4. **Cycle check:** if `order` has all `numCourses` courses return it, otherwise return `[]`.

## Visual

The example graph (arrow = "must come before"):

```mermaid
flowchart LR
    C0["course 0"] --> C2["course 2"]
    C1["course 1"] --> C2
    C2 --> C3["course 3"]
    C2 --> C4["course 4"]
    C3 --> C4
```

Trace of Kahn's algorithm (in-degree listed for courses 0..4):

| Step | Pop | `order` | In-degrees after | Queue after |
|---|---|---|---|---|
| start | | `[]` | 0, 0, 2, 1, 2 | 0, 1 |
| 1 | 0 | `[0]` | 0, 0, **1**, 1, 2 | 1 |
| 2 | 1 | `[0, 1]` | 0, 0, **0**, 1, 2 | 2 |
| 3 | 2 | `[0, 1, 2]` | 0, 0, 0, **0**, **1** | 3 |
| 4 | 3 | `[0, 1, 2, 3]` | 0, 0, 0, 0, **0** | 4 |
| 5 | 4 | `[0, 1, 2, 3, 4]` | all 0 | empty → 5 courses = all, return it |

## Complexity

- **Time:** O(V + E). Every course is queued once and every edge decremented once.
- **Space:** O(V + E) for the adjacency lists, in-degrees and queue.

Brute force: repeatedly scan all courses for one whose prerequisites are all taken, O(V · (V + E)).

## Common mistakes

- Building the edge the wrong way round (`course → pre`), which produces the order reversed.
- Returning a partial `order` when there's a cycle instead of `[]`.
- Checking the answer against one exact list in tests when several orders are valid.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [course-schedule-ii](https://leetcode.com/problems/course-schedule-ii/)
