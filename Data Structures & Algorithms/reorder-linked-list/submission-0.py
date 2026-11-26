# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slw, fst = head, head.next
        while fst and fst.next:
            slw=slw.next
            fst=fst.next.next
        prev=None
        curr=slw.next
        slw.next=None
        while curr:
            nxt= curr.next
            curr.next=prev
            prev=curr
            curr=nxt
        start=head
        end=prev
        while end:
            tmp1, tmp2 = start.next, end.next
            start.next=end
            start=tmp1
            end.next=start
            end=tmp2



