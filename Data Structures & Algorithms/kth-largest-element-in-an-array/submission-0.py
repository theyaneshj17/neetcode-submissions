class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        maxheap =[]


        for i in range(len(nums)):

            heapq.heappush(maxheap, -nums[i])
            

        for i in range(0, k):

            ele = heapq.heappop(maxheap)

        return -ele

        