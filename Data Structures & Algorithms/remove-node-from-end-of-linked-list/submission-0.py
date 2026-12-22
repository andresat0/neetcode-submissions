# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        l = 0
        current = head

        while current:
            current = current.next
            l += 1

        steps = l - n
        dummy = ListNode(0, head)
        current = dummy
        
        for i in range(steps):
            current = current.next

        current.next = current.next.next

        return dummy.next
