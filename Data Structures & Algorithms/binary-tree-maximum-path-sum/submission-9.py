# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        # Very similar logic to finding max diameter, instead we are
        # using node values. When calculating max sum we can get from
        # left and right subtrees, we need to decide if it's even worth
        # it to include (could be negative) and therefore would have max 0.
        res = [root.val]

        def dfs(curr):
            if not curr:
                return 0
            
            leftMax = max(dfs(curr.left), 0)
            rightMax = max(dfs(curr.right), 0)
            res[0] = max(res[0], curr.val + leftMax + rightMax)
            return curr.val + max(leftMax, rightMax)
        
        dfs(root)
        return res[0]
        