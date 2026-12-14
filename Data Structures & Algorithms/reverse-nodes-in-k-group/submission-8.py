# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        # Reverse group by group, keeping track of the previous, current (kth node),
        # and next group until we can no longer do so (reached the end or not 
        # enough nodes)
        dummy, curr = ListNode(0, head), head
        groupPrev = dummy

        while True:
            kth = self.getKth(groupPrev, k)
            if not kth:
                break

            groupNext = prev = kth.next
            while curr != groupNext:
                tmp = curr.next
                curr.next = prev
                prev = curr
                curr = tmp
            
            tmp = groupPrev.next
            groupPrev.next = kth
            groupPrev = tmp
        
        return dummy.next

    def getKth(self, node, k):
        curr = node
        while curr and k > 0:
            curr = curr.next
            k -= 1
        
        return curr