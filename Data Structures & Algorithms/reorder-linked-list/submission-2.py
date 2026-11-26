# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slw , fst = head,  head.next
        while fst and fst.next:
            slw=slw.next
            fst=fst.next.next
        prev=None
        curr=slw.next
        slw.next=None
        while curr:
            temp = curr.next
            curr.next=prev
            prev=curr
            curr=temp
        head1 , head2 = head, prev
        while head2:
            tmp1, tmp2 = head1.next, head2.next
            head1.next=head2
            head2.next=tmp1
            head1 = tmp1
            head2 = tmp2
