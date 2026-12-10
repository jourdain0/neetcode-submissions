class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        # Use a max heap to quickly get the two heaviest stones every round
        heapq.heapify_max(stones)

        while len(stones) >= 2:
            x, y = heapq.heappop_max(stones), heapq.heappop_max(stones)
            if x == y:
                continue
            heapq.heappush_max(stones, abs(x - y))
        
        return stones[0] if stones else 0