class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # Use Counter to make frequency list of tasks, use a max heap
        # to get the task with the highest frequency we can complete at
        # the moment, and use a queue to keep track of when times we can
        # complete the next identical task
        count = Counter(tasks)
        maxHeap = [cnt for cnt in count.values()]
        heapq.heapify_max(maxHeap)
        q = deque()
        time = 0

        while maxHeap or q:
            time += 1

            # If maxHeap is currently empty, then we can just skip to
            # the earliest time right before a task will be available
            if not maxHeap:
                time = q[0][1]
            # Otherwise, we complete the available task with the
            # highest frequency and add it to the queue if there are
            # any more identical tasks
            else:
                cnt = heapq.heappop_max(maxHeap) - 1
                if cnt:
                    q.append([cnt, time + n])
            
            # We can add back the first task in a queue if we've
            # reached the time right before it's available
            if q and time == q[0][1]:
                heapq.heappush_max(maxHeap, q.popleft()[0])
            
        return time