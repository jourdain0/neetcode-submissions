# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # For every group, find kth node, reverse that group, and move onto next
        # group. If kth node is None, then we've reversed all the groups we can.
        dummy = ListNode(0, head)
        groupPrev = dummy
        curr = head

        while True:
            kth = self.getKth(groupPrev, k)
            if not kth:
                break
            
            groupNext = kth.next
            prev = groupNext
            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            tmp = groupPrev.next
            groupPrev.next = prev
            groupPrev = tmp
        
        return dummy.next

        
    def getKth(self, node, k):
        curr = node

        while curr and k:
            curr = curr.next
            k -= 1
        
        return curr