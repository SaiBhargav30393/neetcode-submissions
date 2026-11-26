# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head):
        
        slw, fst = head, head
        while fst and fst.next:
            slw=slw.next
            fst=fst.next.next
            if slw==fst:
                return True
        return False
