class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Use an adjacency list for the edges, traverse the tree with dfs.
        # We should visit every node and not encounter a cycle to be valid.
        adj = [[] for _ in range(n)]
        for n1, n2 in edges:
            adj[n1].append(n2)
            adj[n2].append(n1)
        visit = set()
        
        def dfs(i, prev):
            if i in visit:
                return False
            
            visit.add(i)
            for j in adj[i]:
                if j == prev:
                    continue
                if not dfs(j, i):
                    return False
            
            return True
        
        return dfs(0, -1) and len(visit) == n