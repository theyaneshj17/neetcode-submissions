class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:



        hashmap={}

        for i in range(len(nums)):
            hashmap[nums[i]]= 1 + hashmap.get(nums[i],0)

        i=0
        maxlength =0

        for key, value in hashmap.items():
            length=0
            if key-1 not in hashmap:
                while key + length in hashmap:
                    
                    length+=1
                maxlength = max(length, maxlength)

        return maxlength

