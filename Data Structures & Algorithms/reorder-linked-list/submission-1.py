# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slw, fst = head, head.next
        #slow and fst pointer
        while fst and fst.next:
            slw=slw.next
            fst=fst.next.next
        prev= None
        curr= slw.next
        slw.next = None
        # Reverse linked list
        while curr:
            temp = curr.next
            curr.next=prev
            prev=curr
            curr=temp
        start , end = head, prev
        #merging linked list
        while end:
            temp1, temp2 = start.next, end.next
            start.next = end
            start = temp1
            end.next = start
            end = temp2
