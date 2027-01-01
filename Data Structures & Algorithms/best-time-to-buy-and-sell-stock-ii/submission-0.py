class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        start = prices[0]
        
        n = len(prices)

        i=1
        j=0

        result=0

        while i<n:

            if prices[i]< start:
                start = prices[i]
            elif prices[i]>start:
                result +=prices[i]- start
                
                start=prices[i]
                  

            i+=1

        return result
