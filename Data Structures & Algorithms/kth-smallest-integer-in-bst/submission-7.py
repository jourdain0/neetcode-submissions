# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        # Traverse the BST via DFS and use a stack to keep track of
        # nodes to follow in DFS manner. We go as far left as we can go
        # and decrement k until we reach 0 (meaning we've reached kth smallest
        # integer). We go right at each leftmost node if we haven't reached k == 0.
        curr = root
        stack = []

        while True:
            while curr:
                stack.append(curr)
                curr = curr.left
            
            curr = stack.pop()
            k -= 1
            if not k:
                return curr.val
            curr = curr.right