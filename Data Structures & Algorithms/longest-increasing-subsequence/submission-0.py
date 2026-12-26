class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        T = [1] * len(nums)

        for i  in range(1,len(nums)):

            for j in range(0,i):

                if nums[j] < nums[i]:

                    T[i] = max(T[i], 1 + T[j])

        return max(T)
        