class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:


        n = len(nums)


        prefix =[0]* len(nums)

        prefix[0]=1

        hashmap={}

        for i in range(len(nums)):
            hashmap[nums[i]]= 1 + hashmap.get(nums[i],0)

        i=0
        maxlength =0
        for i in range(len(nums)):
            length =0

            while nums[i]+ length in hashmap:
                
                length+=1
            maxlength = max(length, maxlength)

        return maxlength

