class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Use an adjacency list, a visit set, and dfs search as normal.
        # This time we start a dfs search on nodes we haven't visited and
        # increment number of components each time we do so.
        adj = {i:[] for i in range(n)}
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)
        visit = set()

        def dfs(i, prev):
            if i in visit:
                return
            
            visit.add(i)
            for j in adj[i]:
                if j == prev:
                    continue
                dfs(j, i)
            
        res = 0
        for i in range(n):
            if i in visit:
                continue
            dfs(i, -1)
            res += 1
        
        return res