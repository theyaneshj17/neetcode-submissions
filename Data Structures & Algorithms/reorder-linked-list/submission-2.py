# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        if not head or not head.next:

            return

        middle = self.findmiddle(head)

        secondhalf = middle.next

        middle.next  = None

        revesesecondhalf = self.reverselist(secondhalf)

        mergelists = self.mergelist(head, revesesecondhalf)


    
    def findmiddle(self, head:Optional[ListNode]) -> ListNode:

        slow, fast = head,head

        while fast.next and fast.next.next:

            slow = slow.next

            fast = fast.next.next

        return slow

    
    def reverselist(self, head:ListNode) -> ListNode:

        prev, curr = None, head

        while curr:

            nxt = curr.next

            curr.next = prev

            prev = curr

            curr = nxt

        return prev


    def mergelist(self, first: ListNode, second: ListNode) -> None:

        while second:

            firstnxt = first.next

            secondnxt = second.next

            first.next = second

            second.next  =firstnxt

            first = firstnxt

            second = secondnxt




    


        