# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Use two pointers, one starting at head and the other at head.next
        # Create an initial gap of size n so that when we move each pointer,
        # once the second one reaches the end, the node to remove is right
        # after the first one

        # Have a dummy node pointing to head, in the edge cast where we want to
        # remove head
        dummy = left = ListNode(0, head)
        right = head
        while n:
            right = right.next
            n -= 1
        
        while right:
            left = left.next
            right = right.next
        
        left.next = left.next.next
        return dummy.next