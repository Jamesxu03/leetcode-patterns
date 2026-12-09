# Course Schedule

**NeetCode 150** · Graphs · Medium · LeetCode #207

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

There are `numCourses` courses labelled `0` to `numCourses - 1`. Each pair `[a, b]` in
`prerequisites` means "you must finish `b` before you can start `a`". Is it possible to finish
every course?

```python
def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool
```

**Example:** `numCourses = 4`, `prerequisites = [[1, 0], [2, 1], [3, 2], [1, 3]]` → `False`:
course 1 needs 3, 3 needs 2, and 2 needs 1, so none of those three can ever start.

## Key idea

Courses are nodes and prerequisites are directed edges. All courses can be finished **if and only
if the graph has no cycle**. DFS finds a cycle by remembering which nodes are on the **current
path**: reaching one of those again means we've gone round a loop. Nodes already proven fine are
marked done, so each node is fully explored only once. Re-running a search from scratch for every
course would repeat the same work.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Build the graph:** `needs[course]` = list of its prerequisites.
2. **Check the state:** state `1` (on the current path) → cycle, return `False`; state `2`
   (already cleared) → return `True`.
3. **Explore:** set state `1`, then DFS into every prerequisite; any `False` propagates up.
4. **Clear it:** all prerequisites are fine, so set state `2` and return `True`.
5. **Every course:** run the DFS from each course (the graph may be in several pieces).

## Visual

The prerequisite graph (arrow = "must come before"):

```mermaid
flowchart LR
    C0["course 0"] --> C1["course 1"]
    C1 --> C2["course 2"]
    C2 --> C3["course 3"]
    C3 -->|"closes the loop"| C1
```

Trace of the DFS (states: 0 = new, 1 = on path, 2 = done):

| Step | Call | Its prerequisites | States of 0, 1, 2, 3 after | Note |
|---|---|---|---|---|
| 1 | dfs(0) | none | 2, 0, 0, 0 | course 0 is cleared |
| 2 | dfs(1) | 0, 3 | 2, 1, 0, 0 | 1 is on the path |
| 3 | → dfs(0) | | same | already done → True |
| 4 | → dfs(3) | 2 | 2, 1, 0, 1 | 3 on the path |
| 5 | → → dfs(2) | 1 | 2, 1, 1, 1 | 2 on the path |
| 6 | → → → dfs(1) | | | state 1 → **cycle**, return False all the way up |

## Complexity

- **Time:** O(V + E). Each course is fully explored once and each prerequisite edge followed once.
- **Space:** O(V + E) for the adjacency lists, plus O(V) for the states and the recursion.

Brute force: for every course, search all paths from it to see if it returns to itself,
O(V · (V + E)).

## Common mistakes

- Using a single `visited` set: a node visited on an *earlier, finished* path is not a cycle,
  so you need "on the current path" and "done" as separate states.
- Forgetting to start a DFS from every course; a cycle may be in a part not reachable from 0.
- Stopping after the first course's DFS succeeds: every course must pass, hence `all(...)`.
- A long prerequisite chain can exceed Python's default recursion limit of 1000; raise it or
  use Kahn's algorithm (see Course Schedule II).

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [course-schedule](https://leetcode.com/problems/course-schedule/)
