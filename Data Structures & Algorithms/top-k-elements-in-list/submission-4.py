class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:

        hashmap={}

        for i in range(len(nums)):

            hashmap[nums[i]]=1+hashmap.get(nums[i], 0)

        minheap=[]

        for key, value in hashmap.items():

            if (not minheap or len(minheap)<k):

                heapq.heappush(minheap, [value, key])

            elif value >  minheap[0][0]:

                heapq.heappop(minheap)

                heapq.heappush(minheap, [value, key])


        result=[]

       
        for i in range(len(minheap)):

            result.append(heapq.heappop(minheap)[1])

        return result
        