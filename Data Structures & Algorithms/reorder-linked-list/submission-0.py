# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        middle = head
        fast = head.next

        while fast and fast.next:

            middle = middle.next
            fast = fast.next.next

        current = middle.next
        middle.next = None

        prev = None

        while current:

            next_node = current.next
            current.next = prev

            prev = current
            current = next_node

        first = head
        second = prev

        while first and second:
            next_first = first.next
            next_second = second.next

            first.next = second
            second.next = next_first

            first = next_first
            second = next_second