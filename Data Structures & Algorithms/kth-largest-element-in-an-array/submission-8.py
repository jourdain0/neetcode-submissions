class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Use a min heap of size k so that we keep the k largest elements
        # and when we pop, we get the kth largest element. We also achieve
        # nlogk time since we only sort at most k elements in the heap.
        
        minHeap = []
        heapq.heapify(minHeap)

        for num in nums:
            heapq.heappush(minHeap, num)
            if len(minHeap) > k:
                heapq.heappop(minHeap)
        
        return minHeap[0]