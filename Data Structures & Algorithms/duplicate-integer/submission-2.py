class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        hashi ={}

        for i in range(len(nums)):

            if nums[i] in hashi:

                return True

            hashi[nums[i]]=i

        return False