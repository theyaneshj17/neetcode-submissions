# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        dummy = ListNode()

        dummy.next = head

       

        group_prev = dummy

        def get_kth_group(curr, k):

            while curr and k>0:

                curr = curr.next

                k-=1

            return curr


        while True:



            kthnode = get_kth_group(group_prev, k)

            if not kthnode:

                break

            group_next =kthnode.next



            prev, curr = group_next,group_prev.next

            while curr != group_next:

                nxt = curr.next

                curr.next = prev

                prev = curr

                curr = nxt

            tmp = group_prev.next

            group_prev.next =kthnode

            group_prev = tmp

          

            



        return dummy.next

