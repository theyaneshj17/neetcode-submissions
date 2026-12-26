class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        i=0

        j=1

        n = len(prices)

        start = prices[0]

        result =0
        while j < n:
            
            if prices[j] < prices[i]:

                i=j

            result = max(result, prices[j]- prices[i])


            j+=1

        return result


        