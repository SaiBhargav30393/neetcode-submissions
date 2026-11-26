# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head):
        if not head:
            return False
        slw, fst = head, head.next
        while slw != fst:
            if not fst or not fst.next:
                return False
            slw = slw.next
            fst = fst.next.next
        return True
