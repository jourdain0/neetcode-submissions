class MedianFinder:

    def __init__(self):
        # Use a max heap to keep track of the smaller numbers and a min heap
        # to keep track of the larger numbers. Make sure their sizes are always
        # within 1 so that when we need to find median, we can do so in O(1) time
        self.small, self.large = [], []
        

    def addNum(self, num: int) -> None:
        if not self.small or num < self.small[0]:
            heapq.heappush_max(self.small, num)
        else:
            heapq.heappush(self.large, num)
        
        if len(self.small) > len(self.large) + 1:
            val = heapq.heappop_max(self.small)
            heapq.heappush(self.large, val)
        elif len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush_max(self.small, val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return self.small[0]
        elif len(self.large) > len(self.small):
            return self.large[0]
        else:
            return (self.small[0] + self.large[0]) / 2
        