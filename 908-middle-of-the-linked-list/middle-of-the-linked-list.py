# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def middleNode(self, head: ListNode | None) -> ListNode | None:
        """
        count=0
        temp=head
        while temp!=None:
            temp=temp.next
            count+=1
        half=count//2
        temp=head
        for i in range(half):
            temp=temp.next
        return temp  
        """
        #second method fast and slow approach or tortise hare approach
        slow=fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next
        return slow

        