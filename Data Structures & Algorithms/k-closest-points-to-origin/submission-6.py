class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Use a max heap of size k to get the k closest points
        # (when we pop from max heap we pop the point with the greatest distance,
        # keeping the k closest points)
        maxHeap = []
        heapq.heapify_max(maxHeap)

        for x, y in points:
            dist = math.sqrt(x**2 + y**2)
            heapq.heappush_max(maxHeap, [dist, x, y])
            if len(maxHeap) > k:
                heapq.heappop_max(maxHeap)
        
        res = []
        while maxHeap:
            _, x, y = heapq.heappop_max(maxHeap)
            res.append([x, y])
        
        return res