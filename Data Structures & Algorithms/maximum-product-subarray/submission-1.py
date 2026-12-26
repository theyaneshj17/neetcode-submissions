class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        leftproduct =1
        rightproduct =1
        max1 =float('-inf')
        n=len(nums)
        for i in range(len(nums)):

            if leftproduct == 0:
                leftproduct =1
            if rightproduct ==0:
                rightproduct =1


            leftproduct = leftproduct * nums[i]
            rightproduct = rightproduct * nums[n-1-i]

            max1 = max(max1, leftproduct, rightproduct)
        return max1

        