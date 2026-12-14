# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # Search the tree via DFS and keep track of maximum value along each
        # node's path
        res = 0
        
        def dfs(node, maxVal):
            nonlocal res

            if not node:
                return
            
            res += 1 if node.val >= maxVal else 0
            maxVal = max(maxVal, node.val)
            dfs(node.left, maxVal)
            dfs(node.right, maxVal)

        dfs(root, root.val)
        return res