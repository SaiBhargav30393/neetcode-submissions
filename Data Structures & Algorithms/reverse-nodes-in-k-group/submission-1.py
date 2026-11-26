class Solution:
    def reverseLL(self, l: ListNode, k: int) -> ListNode:
        prev = None
        curr = l

        for _ in range(k):
            temp = curr.next
            curr.next = prev
            prev = curr
            curr = temp

        return prev

    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        l = head
        result_head = head
        prev_tail = None  # ADD: remember the previous group's tail

        def canReverse(l: ListNode, k: int) -> tuple[bool, Optional[ListNode]]:
            curr = l
            for _ in range(k):
                if curr is None:
                    return False, None
                curr = curr.next
            return True, curr

        while l:
            can_reverse, next_group = canReverse(l, k)
            if not can_reverse:
                break

            r = self.reverseLL(l, k)

            if prev_tail is None:  # First group
                result_head = r
            else:
                prev_tail.next = r  # ADD: link the previous tail to this group's new head

            l.next = next_group
            prev_tail = l  # ADD: save this group's tail before moving l
            l = next_group

        return result_head