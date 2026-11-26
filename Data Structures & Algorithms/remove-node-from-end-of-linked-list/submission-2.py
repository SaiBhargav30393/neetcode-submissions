# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        if not head.next:
            return None
        dummy = ListNode(0, head)
        slw = fst = dummy
        while n!=0:
            fst=fst.next
            n-=1
        while fst.next:
            slw=slw.next
            fst=fst.next
        slw.next=slw.next.next
        return dummy.next