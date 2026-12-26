class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        

        hashmap={}

        for i in range(len(nums)):

            hashmap[nums[i]] = 1 + hashmap.get(nums[i], 0)


        maxheap=[]

        for key, value in hashmap.items():

            heapq.heappush(maxheap, [-value, key])

        result =[]

        for i in range(0, k):

            ele = heapq.heappop(maxheap)

            result.append(ele[1])

        return result


