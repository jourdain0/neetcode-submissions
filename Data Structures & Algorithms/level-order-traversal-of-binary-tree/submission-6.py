# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # Standard BFS things
        if not root:
            return []

        res = []
        queue = [root]
        
        while queue:
            levelSize = len(queue)
            newLevel = []

            for i in range(levelSize):
                node = queue.pop(0)
                newLevel.append(node.val)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            
            res.append(newLevel)
        
        return res