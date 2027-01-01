class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:



        hashmap={}

        for i in range(len(nums)):
            hashmap[nums[i]]= 1 + hashmap.get(nums[i],0)

        i=0
        maxlength =0
        for i in range(len(nums)):
            length =0

            if nums[i]- 1 not in hashmap:

                while nums[i]+ length in hashmap:
                    
                    length+=1
                maxlength = max(length, maxlength)

        return maxlength

