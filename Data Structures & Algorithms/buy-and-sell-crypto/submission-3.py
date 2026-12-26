class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        result =0
        left = 0
        right =1

        while right < len(prices):

        
            if prices[left] < prices[right]:

                profit = prices[right] - prices[left]
                result = max(result, profit)

            else:
                left=right
            #regardless of condition, i need to update right pointer
            right+=1
        return result
        