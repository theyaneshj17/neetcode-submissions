# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:

        def getkthnode( curr, k):

            while curr and k>0:
                curr = curr.next
                k=k-1

            return curr

       
        dummy = ListNode(0, head)
        groupprev = dummy


        while True:

            kthnode = getkthnode(groupprev, k)

            if not kthnode:

                break

            else:

                prev, curr = kthnode.next, groupprev.next
                #
                groupnext = kthnode.next

                while curr != groupnext:

                    nxt = curr.next

                    curr.next = prev

                    prev = curr

                    curr = nxt

                tmp = groupprev.next

                groupprev.next = kthnode

                groupprev = tmp

        return dummy.next










        