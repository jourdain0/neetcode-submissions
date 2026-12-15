class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        # Use a min heap to keep k largest elements in the stream
        self.minHeap = []
        heapq.heapify(self.minHeap)
        self.k = k

        for num in nums:
            heapq.heappush(self.minHeap, num)

            if len(self.minHeap) > k:
                heapq.heappop(self.minHeap)

    def add(self, val: int) -> int:
        heapq.heappush(self.minHeap, val)

        if len(self.minHeap) > self.k:
            heapq.heappop(self.minHeap)
        
        return self.minHeap[0]
