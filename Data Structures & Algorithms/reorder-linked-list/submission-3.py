# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:

        middle = self.get_middle(head)

        secondhalf = middle.next

        middle.next = None

        reversesecondhalf = self.get_reverse(secondhalf)

        self.merge_list(head, reversesecondhalf)

    
    def get_middle(self, head) -> ListNode:

        slow, fast = head, head

        while fast.next and fast.next.next:

            slow = slow.next

            fast = fast.next.next

        return slow

    
    def get_reverse(self, head) -> ListNode:

        prev, curr = None, head

        while curr:

            next = curr.next

            curr.next = prev

            prev = curr

            curr = next

        return prev

    def merge_list(self, firsthalf, secondhalf):

        while secondhalf:


            first_next = firsthalf.next

            secondhalf_next = secondhalf.next

            firsthalf.next =  secondhalf

            secondhalf.next = first_next

            firsthalf = first_next

            secondhalf = secondhalf_next















