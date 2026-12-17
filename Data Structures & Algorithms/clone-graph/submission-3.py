"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # Use DFS to traverse node and its neighbors, save clones in a hash
        # map, and return cloned nodes.
        oldToNew = {None: None}

        curr = node
        
        def dfs(node):
            if not node:
                return None
            
            if node in oldToNew:
                return oldToNew[node]
            
            clone = Node(node.val)
            oldToNew[node] = clone
            for nei in node.neighbors:
                clone.neighbors.append(dfs(nei))
            
            return clone
        
        return dfs(node)