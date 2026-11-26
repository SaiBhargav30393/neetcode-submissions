class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        curr, ln = head, 0

        while curr:
            ln += 1
            curr = curr.next

        curr = head

        def rev(curr):
            prev = None
            j = 0

            while j < k:
                temp = curr.next
                curr.next = prev
                prev = curr
                curr = temp
                j += 1

            return prev, curr

        dummy = ListNode(-1, head)
        groupPrev = dummy

        for i in range(0, ln, k):
            if i + k > ln:
                break

            oldHead = curr
            newHead, curr = rev(curr)

            groupPrev.next = newHead
            oldHead.next = curr

            groupPrev = oldHead

        return dummy.next