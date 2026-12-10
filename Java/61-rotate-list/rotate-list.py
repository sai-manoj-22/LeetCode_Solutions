# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if head == None or head.next == None:
            return head
        counttemp=head
        count=0
        while counttemp.next != None:
            counttemp=counttemp.next
            count+=1
        count+=1

        while k%count > 0:
            start = head
            temp = head
            prev = None

            while temp.next != None:
                prev = temp
                temp = temp.next

            temp.next = start
            head = temp
            prev.next = None

            k -= 1

        return head