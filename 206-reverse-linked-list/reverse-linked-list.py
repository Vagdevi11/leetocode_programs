# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
        """
        l=[]
        temp=head
        while temp!=None:
            l.append(temp.val)
            temp=temp.next
        l.reverse()    
        temp2=head
        i=0
        while temp2!=None:
            temp2.val= l[i]
            temp2=temp2.next
            i+=1
        return head 
        """
        #the method to change the links
        prev=next=None
        curr=head
        while curr!=None:
            next=curr.next
            curr.next=prev
            prev=curr
            curr=next
        return prev       