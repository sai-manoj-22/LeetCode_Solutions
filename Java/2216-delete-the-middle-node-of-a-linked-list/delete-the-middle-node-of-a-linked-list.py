# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def deleteMiddle(self, head: ListNode | None) -> ListNode | None:
        temp = None
        slow=head
        fast = head
        if head.next == None:
            return None
        while (fast!=None and fast.next!=None):
            fast=fast.next.next
            
            temp=slow
            slow=slow.next
        temp.next=slow.next

        return head

        