class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(-1, head)
        curr, reconnect = dummy, head

        while n:
            reconnect = reconnect.next
            n -= 1

        while reconnect:
            curr = curr.next
            reconnect = reconnect.next

        curr.next = curr.next.next

        return dummy.next