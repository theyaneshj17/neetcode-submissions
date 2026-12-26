class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)

        prefix =[0] * n

        suffix =[0] * n


        

        maxheight_left = 0

        maxheight_right =0

        for i in range(1,n):

            maxheight_left = max(maxheight_left, height[i-1])

            prefix[i] =maxheight_left

        for i in range(n-2, -1,-1):

            maxheight_right = max(maxheight_right, height[i+1])

            suffix[i] =maxheight_right

        answer =0

        for i in range(n):

            answer+= max(0, min(prefix[i], suffix[i])-height[i])


        return answer