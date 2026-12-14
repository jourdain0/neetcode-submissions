# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        # Traverse the tree with DFS and keep track of the min and max
        # values the current node can be within
        
        def dfs(curr, minVal, maxVal):
            if not curr:
                return True
            
            if minVal < curr.val < maxVal:
                return dfs(curr.left, minVal, curr.val) and dfs(curr.right, curr.val, maxVal)
            else:
                return False
        
        return dfs(root, float('-inf'), float('inf'))