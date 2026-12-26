# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        node = head

        slow = node

        fast = node

        if not node or not node.next:

            return False

        while fast and fast.next:

            slow = slow.next

            fast = fast.next.next

            if slow == fast:

                return True

        return False
        