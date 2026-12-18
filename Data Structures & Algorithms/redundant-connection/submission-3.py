class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # Union-find, need to really review and understand this strategy/algo
        # The gist: every node starts in its own component, we go through
        # edges list and add edges 1 by 1, if u and v are already in the same
        # component by this point, then we have found the edge that creates a
        # redundant connection
        N = len(edges)
        par = [i for i in range(N+1)] # ith node -> parent node (1 to n)
        rank = [1] * (N+1)
        
        # Finds parent of node n
        def find(n):
            if n != par[n]:
                par[n] = find(par[n])
            return par[n]
        
        # Unions two components, but if nodes n1 and n2 already have the same
        # parent (in same component already) then we have found redunant edge
        def union(n1, n2):
            p1, p2 = find(n1), find(n2)
            # If same parent, already unionized, therefore this edge is redundant
            if p1 == p2:
                return False
            
            # Otherwise, unionize these nodes/components (giving preference to one
            # with the higher rank)
            if rank[p1] > rank[p2]:
                par[p2] = p1
                rank[p1] += rank[p2]
            else:
                par[p1] = p2
                rank[p2] += rank[p1]
            return True
        
        for n1, n2 in edges:
            if not union(n1, n2):
                return [n1, n2]