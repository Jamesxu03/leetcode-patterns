"""
Task Scheduler | NeetCode 150 | Heap / Priority Queue | Medium | LeetCode #621
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: simulate the clock greedily. At each time unit run the task type with the most
copies left (max-heap of counts), then park it in a cooldown queue until it may run
again (time + n). When its cooldown ends, it goes back into the heap. If nothing is
runnable, jump the clock straight to the next cooldown end (those are idle slots).
Time O(T * log 26) = O(T) for T tasks, space O(26) = O(1).
"""
import heapq
from collections import Counter, deque
from typing import Deque, List, Tuple


class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Step 1: count each task type; max-heap of remaining counts (negated)
        heap = [-cnt for cnt in Counter(tasks).values()]
        heapq.heapify(heap)
        cooldown: Deque[Tuple[int, int]] = deque()  # (negated count left, time after which it is released)
        time = 0
        while heap or cooldown:
            time += 1
            # Step 2: nothing can run now, so skip ahead to the next task coming off cooldown
            if not heap:
                time = cooldown[0][1]
            else:
                # Step 3: run the most frequent available task; if copies remain, cool it down
                left = heapq.heappop(heap) + 1   # one copy done (counts are negative)
                if left != 0:
                    cooldown.append((left, time + n))
            # Step 4: a task whose cooldown ends now becomes available again
            if cooldown and cooldown[0][1] == time:
                heapq.heappush(heap, cooldown.popleft()[0])
        # Step 5: the clock value when everything is done is the answer
        return time


if __name__ == "__main__":
    s = Solution()
    assert s.leastInterval(["X", "X", "X", "Y", "Y", "Z"], 2) == 7       # X Y Z X Y idle X
    assert s.leastInterval(["K", "K", "M"], 0) == 3                      # no cooldown, no idles
    assert s.leastInterval(["A", "A", "A"], 3) == 9                      # A _ _ _ A _ _ _ A
    assert s.leastInterval(["A", "B", "C", "D"], 2) == 4                 # all different
    assert s.leastInterval(["P", "P", "P", "Q", "Q", "Q"], 1) == 6       # P Q P Q P Q
    assert s.leastInterval(["A", "A", "B", "B", "C", "C", "D"], 2) == 7  # enough variety to fill gaps
    print("all tests passed")
