# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        count=0
        temp=head
      
        while(temp!=None):
            temp=temp.next
            count+=1
           
        count+=1
        if count-1== n:
            return head.next
        
        deltemp=head
        prev=head
        count1=0
        while(deltemp!=None):
           
            count1+=1
            if(count1==count-n):
                prev.next=deltemp.next
            
            prev=deltemp
            deltemp=deltemp.next
        
        return head

