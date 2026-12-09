# Design Twitter

**NeetCode 150** · Heap / Priority Queue · Medium · LeetCode #355

> Solution code ([`solution.py`](solution.py)) is my own; this write-up and its diagrams are AI-assisted.
> My own timed attempts are logged separately in [`tracker/log.csv`](../../tracker/log.csv).

## The problem (in my words)

Build a tiny social network class. Users can post tweets (each with a unique id), follow and
unfollow other users, and ask for their news feed: the ids of the **10 most recent** tweets written
by themselves or by anyone they currently follow, newest first.

```python
class Twitter:
    def __init__(self)
    def postTweet(self, userId: int, tweetId: int) -> None
    def getNewsFeed(self, userId: int) -> List[int]
    def follow(self, followerId: int, followeeId: int) -> None
    def unfollow(self, followerId: int, followeeId: int) -> None
```

**Example:** user 1 posts 101, user 2 posts 201 then 202, user 1 posts 102. After user 1 follows
user 2, `getNewsFeed(1)` → `[102, 202, 201, 101]`. After unfollowing, it's `[102, 101]` again.

## Key idea

Each user's own tweet list is already sorted by time (we append in posting order). A feed is
therefore **merging k sorted lists** and taking the first 10: put the newest tweet of each relevant
user into a heap, pop the newest overall, and replace it with the next older tweet from the same
author. Collecting every followee's tweets into one list and sorting it costs O(T log T) per feed
for T tweets; the heap only ever touches about 10 + f entries.

## Approach (step by step)

The step labels match the comments in [`solution.py`](solution.py).

1. **State:** a global `clock` that goes down by 1 per tweet (newest = smallest, so Python's
   min-heap pops newest first), `tweets[user]` as a list of `(clock, tweetId)`, `following[user]` as a set.
2. **Post:** append `(clock, tweetId)` to the author's list, then `clock -= 1`.
3. **Follow / unfollow:** `add` / `discard` in the set (ignore following yourself).
4. **Seed the heap:** for the user and each followee, push their newest tweet as
   `(clock, tweetId, author, index)`.
5. **Merge:** pop the newest, add it to the feed, push the same author's tweet at `index - 1` if
   there is one; stop at 10 tweets or an empty heap.

## Visual

How `getNewsFeed` merges the per-user lists:

```mermaid
flowchart TD
    A["People = followees plus the user"] --> B["Push each person's newest tweet"]
    B --> C{"Heap empty, or feed has 10?"}
    C -->|"yes"| D["Return feed"]
    C -->|"no"| E["Pop newest tweet overall, add to feed"]
    E --> F{"Author has an older tweet?"}
    F -->|"yes"| G["Push author's next older tweet"]
    F -->|"no"| C
    G --> C
```

State after the four posts (clock values in brackets):

```
user 1: [ (0) 101, (-3) 102 ]        newest at the end
user 2: [ (-1) 201, (-2) 202 ]
```

Trace of `getNewsFeed(1)` while following user 2:

| Step | Heap (clock: tweet) | Popped | Pushed next | Feed |
|---|---|---|---|---|
| seed | -3: 102, -2: 202 | — | — | [] |
| 1 | -3: 102, -2: 202 | 102 (user 1) | 0: 101 | [102] |
| 2 | -2: 202, 0: 101 | 202 (user 2) | -1: 201 | [102, 202] |
| 3 | -1: 201, 0: 101 | 201 (user 2) | — (no older) | [102, 202, 201] |
| 4 | 0: 101 | 101 (user 1) | — | [102, 202, 201, 101] |

## Complexity

- **Time:** `postTweet`, `follow`, `unfollow` are O(1). `getNewsFeed` is O(f + 10 log f) for f
  followees: build the heap in O(f), then at most 10 pops and pushes.
- **Space:** O(U + T): sets for U users and every tweet stored once.

The brute force feed (gather all followees' tweets, sort, take 10) is O(T log T) per call.

## Common mistakes

- Forgetting to include the user's **own** tweets in their feed.
- Letting `unfollow(x, x)` remove the user from their own feed; adding the user separately (not via
  the follow set) avoids that.
- Using a counter that goes up and a min-heap, which returns the *oldest* tweets first.
- Returning more than 10 ids.

## Code

[`solution.py`](solution.py). Run `python3 solution.py` to check the tests.

---
Practice it on LeetCode: [design-twitter](https://leetcode.com/problems/design-twitter/)
