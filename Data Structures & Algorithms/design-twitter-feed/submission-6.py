class Twitter:
    def __init__(self):
        self.posted = defaultdict(list)
        self.followed = defaultdict(set)
        self.time = 0        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.posted[userId].append([self.time, tweetId])
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        max_heap = []
        # make sure userId sees his own feed!
        self.followed[userId].add(userId)
        for u in self.followed[userId]:
            if self.posted[u]:
                time, last = self.posted[u][-1]
                index = len(self.posted[u]) - 1
                heapq.heappush(max_heap, (-time, last, u, index))

        while max_heap and len(res) < 10:
            _, last, u, index = heapq.heappop(max_heap)
            res.append(last)
            if index > 0:
                next_time, next_last = self.posted[u][index - 1]
                heapq.heappush(max_heap, (-next_time, next_last, u, index - 1))

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followed[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        # ".discard()" does not crash if followeeId is not in self.followed[followerId]
        self.followed[followerId].discard(followeeId)

"""
- Time complexity: O(n * log(n)) for "getNewsFeed()", where n = #{users}.
- Space complexity: O(n * (t + f)), where t = max(#{tweets per user}) and f = max(#{followers per user}).
"""