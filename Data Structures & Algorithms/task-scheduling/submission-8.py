class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        count = Counter(tasks)
        maxHeap = [cnt for cnt in count.values()]
        print(maxHeap)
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
                cnt = q.popleft()[0]
                heapq.heappush_max(maxHeap, cnt)
        
        return time