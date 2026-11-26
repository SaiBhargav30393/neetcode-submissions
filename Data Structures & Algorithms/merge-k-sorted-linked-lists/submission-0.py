# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return None
        while len(lists)>1:
            merged=[]
            for i in range(0, len(lists),2):
                li1=lists[i]
                li2=lists[i+1] if i+1<len(lists) else []
                merged.append(self.merge2Lists(li1,li2))
            lists=merged
        return lists[0]


    def merge2Lists(self,l1,l2):
        dummy = ListNode(-1)
        curr1=l1
        curr2=l2
        curr3=dummy
        while curr1 and curr2:
            if curr1.val<curr2.val:
                curr3.next=curr1
                curr1=curr1.next
            else:
                curr3.next=curr2
                curr2=curr2.next
            curr3=curr3.next
        while curr1:
            curr3.next=curr1
            curr1=curr1.next
            curr3=curr3.next
        while curr2:
            curr3.next=curr2
            curr2=curr2.next
            curr3=curr3.next
        return dummy.next