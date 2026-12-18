class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Similar to course schedule problems, use an adjacency list to know
        # which nodes have edges between them, use dfs to traverse those edges
        # and a visit set to track any cycles, in which case the tree is invalid.
        # This time, since edges are undirected, we want to make sure we don't go
        # back to previous node, so we keep track that in each dfs search.
        adj = {i:[] for i in range(n)}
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