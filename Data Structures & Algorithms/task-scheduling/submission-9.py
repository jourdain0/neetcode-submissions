class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Use a max heap for available tasks we can complete, prioritizing
        # tasks with higher counts, Use queue to keep track of the next available
        # time a task will become available.
        count = Counter(tasks)
        maxHeap = [cnt for cnt in count.values()]
        heapq.heapify_max(maxHeap)
        q = deque()
        time = 0

        while q or maxHeap:
            time += 1

            if not maxHeap:
                time = q[0][1]
            else:
                cnt = heapq.heappop_max(maxHeap) - 1
                if cnt:
                    q.append([cnt, time + n])
            
            if q and time == q[0][1]:
                heapq.heappush_max(maxHeap, q.popleft()[0])
        
        return time