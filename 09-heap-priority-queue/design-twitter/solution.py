"""
Design Twitter | NeetCode 150 | Heap / Priority Queue | Medium | LeetCode #355
AI-assisted reference solution. Rationale and diagrams: README.md in this folder.

Idea: each user keeps their own tweets in posting order, stamped with a global clock.
A news feed is "merge k sorted lists, newest first, stop after 10": put the newest tweet
of each followed user (and the user) into a heap, pop the newest overall, and push that
author's next older tweet.
Time: post/follow/unfollow O(1); getNewsFeed O(f + 10 log f) for f followees. Space O(users + tweets).
"""
import heapq
from collections import defaultdict
from typing import DefaultDict, List, Set, Tuple


class Twitter:
    def __init__(self):
        # Step 1: a global clock, each user's tweets, and who each user follows
        self.clock = 0  # goes DOWN with each tweet, so the newest has the smallest value
        self.tweets: DefaultDict[int, List[Tuple[int, int]]] = defaultdict(list)  # user -> [(clock, tweetId)]
        self.following: DefaultDict[int, Set[int]] = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        # Step 2: store the tweet with the current clock value, then tick the clock
        self.tweets[userId].append((self.clock, tweetId))
        self.clock -= 1

    def follow(self, followerId: int, followeeId: int) -> None:
        # Step 3: following is just a set per user (a user always sees their own tweets anyway)
        if followerId != followeeId:
            self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)

    def getNewsFeed(self, userId: int) -> List[int]:
        # Step 4: seed a min-heap with the newest tweet of the user and of everyone they follow
        heap: List[Tuple[int, int, int, int]] = []  # (clock, tweetId, author, index in author's list)
        for author in self.following[userId] | {userId}:
            own = self.tweets.get(author)
            if own:
                idx = len(own) - 1
                clock, tweet_id = own[idx]
                heap.append((clock, tweet_id, author, idx))
        heapq.heapify(heap)
        # Step 5: pop the newest overall, then offer that author's next older tweet; stop at 10
        feed: List[int] = []
        while heap and len(feed) < 10:
            _, tweet_id, author, idx = heapq.heappop(heap)
            feed.append(tweet_id)
            if idx > 0:
                clock, older_id = self.tweets[author][idx - 1]
                heapq.heappush(heap, (clock, older_id, author, idx - 1))
        return feed


if __name__ == "__main__":
    tw = Twitter()
    tw.postTweet(1, 101)
    tw.postTweet(2, 201)
    tw.postTweet(2, 202)
    tw.postTweet(1, 102)
    assert tw.getNewsFeed(1) == [102, 101]              # only own tweets so far
    tw.follow(1, 2)
    assert tw.getNewsFeed(1) == [102, 202, 201, 101]    # merged, newest first
    assert tw.getNewsFeed(2) == [202, 201]              # following is one-way
    tw.unfollow(1, 2)
    assert tw.getNewsFeed(1) == [102, 101]
    tw.unfollow(1, 1)                                   # unfollowing yourself changes nothing
    assert tw.getNewsFeed(1) == [102, 101]

    busy = Twitter()
    for t in range(1, 13):                              # 12 tweets, the feed keeps the newest 10
        busy.postTweet(5, t)
    assert busy.getNewsFeed(5) == [12, 11, 10, 9, 8, 7, 6, 5, 4, 3]
    assert busy.getNewsFeed(9) == []                    # unknown user, nothing to show
    print("all tests passed")
