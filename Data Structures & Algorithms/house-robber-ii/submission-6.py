class Solution:
    def rob(self, nums: List[int]) -> int:
        

        #Edge Test Case, say array has only 1 lenght,
        #nums=[0], skipfirst should handle this


        
        
        
        n = len(nums)

        if n ==1:
            return nums[0]
        
        skip1st = [0] * (n-1)
        skiplast = [0] * (n-1)

        for i in range(0, n-1):
            skiplast[i]= nums[i]

            if n == 1:

                skip1st[i] = nums[i]
            else:
                skip1st[i] = nums[i+1]



        

        def getmax(arr):

            dp=[0]* len(arr)

            m = len(arr)

            if m == 1:
                dp[0] = arr[0]

            else:

                dp[0] = arr[0]
                dp[1] = max(arr[1], arr[0])

            for i in range(2, m):

                dp[i] = max(arr[i]+ dp[i-2], dp[i-1])


            return dp[m-1]


        return max(getmax(skiplast), getmax(skip1st))

