class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        
        result =[]


        #scan till end of num 

        for i in range(len(nums)-k+1):

            max1 =nums[i]

            for j in range(i, i+k):

                if j < len(nums):

                    max1 = max(max1, nums[j])
            

            result.append(max1)



        return result