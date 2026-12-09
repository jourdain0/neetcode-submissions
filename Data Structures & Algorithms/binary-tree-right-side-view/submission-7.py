# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        # BFS, where we need to append rightmost node
        if not root:
            return []
        
        res = []
        queue = [root]

        while queue:
            rightNode = None

            for i in range(len(queue)):
                node = queue.pop(0)
                if node:
                    rightNode = node
                    queue.append(node.left)
                    queue.append(node.right)
            if rightNode:
                res.append(rightNode.val)
        
        return res