class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l=0

        n=len(heights)

        r= n-1

        #water = min (height[left], height[right]) * distance btw them

        maxarea =0

        while l<r:

            distance = r-l

            maxarea = max(maxarea, min(heights[l], heights[r]) * distance)

            if heights[l] < heights[r]:

                l+=1

            else:

                r-=1

            


        return maxarea
            
        