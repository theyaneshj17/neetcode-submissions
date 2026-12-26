class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        count ={}
        for i in range(len(nums)):

            count[nums[i]] = 1+ count.get(nums[i],0)

        maxheap =[]
        for key, values in count.items():
            heapq.heappush(maxheap, [-values, key])
        res =[]
        for i in range(0,k):
            res.append(heapq.heappop(maxheap)[1])

        return res

        


        