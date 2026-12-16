class Twitter:

    def __init__(self):
        # Use hash maps for tweets and following list, and keep track of time
        # Use a max heap to order most recent tweets from the following list
        # of the userId when getting their news feed.
        self.tweetMap = defaultdict(list) # userId: [[tweetId, time]]
        self.followMap = defaultdict(set) # userId: set of followees
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweetMap[userId].append([tweetId, self.time])

    def getNewsFeed(self, userId: int) -> List[int]:
        maxHeap = []
        self.followMap[userId].add(userId)

        for followeeId in self.followMap[userId]:
            if followeeId in self.tweetMap:
                index = len(self.tweetMap[followeeId]) - 1
                tweetId, time = self.tweetMap[followeeId][index]
                heapq.heappush_max(maxHeap, [time, tweetId, followeeId, index])
        
        res = []

        while maxHeap and len(res) < 10:
            _, tweetId, followeeId, index = heapq.heappop_max(maxHeap)
            res.append(tweetId)
            if index > 0:
                index -= 1
                tweetId, time = self.tweetMap[followeeId][index]
                heapq.heappush_max(maxHeap, [time, tweetId, followeeId, index])
        
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:
            self.followMap[followerId].remove(followeeId)
