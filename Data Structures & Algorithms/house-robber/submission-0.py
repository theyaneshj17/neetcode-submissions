class Solution:
    def rob(self, nums: List[int]) -> int:
        n= len(nums)
        dp=[0] * len(nums)

        if len(nums) ==1:

            dp[0] = nums[0]

        else:

            dp[0] =  nums[0]
            dp[1] = max(nums[0], nums[1])

        for i in range(2, len(nums)):

            dp[i] = max(

                nums[i] + dp[i-2],
                dp[i-1]
            )   

        return dp[n-1]    