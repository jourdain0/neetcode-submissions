class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        N = len(points)
        adj = defaultdict(list)
        for i in range(N):
            x1, y1 = points[i]
            for j in range(i+1, N):
                x2, y2 = points[j]
                dist = abs(x1 - x2) + abs(y1 - y2)
                adj[i].append([j, dist])
                adj[j].append([i, dist])
        minHeap = [(0, 0)]
        res = 0
        visit = set()

        while len(visit) < N:
            cost, i = heapq.heappop(minHeap)
            if i in visit:
                continue
            visit.add(i)
            res += cost

            for j, cost in adj[i]:
                if j not in visit:
                    heapq.heappush(minHeap, (cost, j))
        
        return res