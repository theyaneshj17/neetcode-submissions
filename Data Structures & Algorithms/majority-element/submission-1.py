class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        
        '''
        hashmap ={}

        for i in range(len(nums)):

            

            hashmap[nums[i]] = 1+ hashmap.get(nums[i], 0)

            if hashmap[nums[i]] > len(nums)/2:

                return nums[i]

        return -1
        '''

        count = 1

        held = nums[0]

        i=1

        while i < len(nums):

            if nums[i]==held:

                count+=1
            elif count ==0:

                held = nums[i]
            else:

                count-=1


            i+=1

        return held


