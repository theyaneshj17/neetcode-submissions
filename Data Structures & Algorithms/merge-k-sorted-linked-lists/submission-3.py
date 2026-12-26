# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:

        minheap =[]

        dummy = ListNode()

        tail = dummy

        for i, node in enumerate(lists):

            if node:

                heapq.heappush(minheap, (node.val, i, node))

        while minheap:

            val, idx, node = heapq.heappop(minheap)

            tail.next = node

            tail = tail.next

            if node.next:

                heapq.heappush(minheap, (node.next.val,  idx, node.next))

        return dummy.next







