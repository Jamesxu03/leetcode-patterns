# Reconstruct Itinerary

**NeetCode 150** · Advanced Graphs · Hard · LeetCode #332

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

You have a pile of plane tickets, each `[from, to]`. A traveller starts at `"JFK"` and must use
**every ticket exactly once**, one after another. Rebuild the trip as a list of airports. If more
than one trip works, return the one that comes first alphabetically (compare airport by airport).
At least one valid trip is guaranteed.

```python
def findItinerary(self, tickets: List[List[str]]) -> List[str]
```

**Example:** `tickets = [["JFK","AAA"],["JFK","BBB"],["BBB","JFK"]]` → `["JFK","BBB","JFK","AAA"]`.
Going to `AAA` first looks better alphabetically, but `AAA` has no way out, so the trip would end
with two tickets unused.

## Key idea

Using every edge once is an **Eulerian path**. **Hierholzer's algorithm** finds it in linear time:
always take the smallest unused ticket; when you reach an airport with nothing left, that airport
is "finished" and belongs at the **end** of the remaining route. Collect finished airports and
reverse at the end. Dead ends (like `AAA`) are finished first, so they land last automatically.
Plain backtracking (try smallest, undo on failure) also works but can be exponential in bad cases.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **Sorted adjacency lists:** sort the tickets in reverse and append, so `adj[a].pop()` always
   returns the smallest remaining destination in O(1).
2. **Walk forward with a stack:** look at the top airport. If it still has a ticket, pop that
   ticket and push its destination.
3. **Finish an airport:** if it has no tickets left, pop it from the stack into `route`.
4. **Reverse:** `route` holds airports in finishing order, which is the trip backwards.

## Visual

The tickets as a graph (edge labels show which ticket the algorithm uses first):

```mermaid
flowchart LR
    J["JFK"] -->|"1st pop: smallest"| A["AAA, dead end"]
    J -->|"2nd pop"| B["BBB"]
    B -->|"3rd pop"| J
    A --> F["AAA finished first, so it ends the trip"]
```

Trace:

| Step | Stack (bottom → top) | Top has a ticket? | `route` |
|---|---|---|---|
| 1 | JFK | yes → go AAA | [] |
| 2 | JFK, AAA | no → finish AAA | [AAA] |
| 3 | JFK | yes → go BBB | [AAA] |
| 4 | JFK, BBB | yes → go JFK | [AAA] |
| 5 | JFK, BBB, JFK | no → finish JFK | [AAA, JFK] |
| 6 | JFK, BBB | no → finish BBB | [AAA, JFK, BBB] |
| 7 | JFK | no → finish JFK | [AAA, JFK, BBB, JFK] |

Reversed: **JFK → BBB → JFK → AAA**.

## Complexity

- **Time:** O(E log E). Sorting the tickets dominates; the walk itself pushes and pops each ticket once.
- **Space:** O(E). Adjacency lists, stack and route.

Backtracking DFS (NeetCode's video approach) is simpler to invent but can revisit the same
choices many times: worst case exponential.

## Common mistakes

- Greedy "always fly to the smallest airport" without backtracking or Hierholzer: it gets stuck
  at dead ends like `AAA`.
- Appending airports when you **arrive** instead of when they're **finished**: the order breaks.
- Forgetting duplicate tickets: the same `[from, to]` can appear twice and must be used twice, so
  use a list, not a set.
- Forgetting to reverse `route` at the end.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [reconstruct-itinerary](https://leetcode.com/problems/reconstruct-itinerary/)
