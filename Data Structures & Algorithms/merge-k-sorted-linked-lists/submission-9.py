# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        # We will merge the lists by breaking down the list into a left
        # and right half through recursion. We will merge two lists at a time.
        if not lists:
            return None
        if len(lists) == 1:
            return lists[0]
        
        m = len(lists) // 2
        left = self.mergeKLists(lists[:m])
        right = self.mergeKLists(lists[m:])
        return self.mergeTwoLists(left, right)
    
    def mergeTwoLists(self, list1, list2):
        dummy = curr = ListNode()

        while list1 and list2:
            if list1.val < list2.val:
                curr.next = list1
                list1 = list1.next
            else:
                curr.next = list2
                list2 = list2.next
            curr = curr.next
        
        curr.next = list1 or list2
        
        return dummy.next