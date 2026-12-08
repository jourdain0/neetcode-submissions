# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        # Need two pointers with a gap equal to size n so that when the pointer
        # that is ahead reaches the end, the node to remove will be ahead of the
        # first pointer
        
        dummy = ListNode(0, head)
        left, right = dummy, head

        while n:
            right = right.next
            n -= 1
        
        while right:
            left = left.next
            right = right.next
        
        left.next = left.next.next
        return dummy.next
