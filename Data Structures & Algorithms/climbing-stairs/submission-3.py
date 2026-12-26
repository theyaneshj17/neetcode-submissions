class Solution:
    def climbStairs(self, n: int) -> int:

        dp =[0] * (n+1)


        if n==1:
            return 1
        if n==2:
            return 2

        if n==3:
            return 3
        if n==4:
            return 5

        dp[1] =1

        dp[2]= 2  #It can be one 2 or 1+1

        dp[3]= 3#It can be 1,1,1 or 2,1 or 1, 2
        

        dp[4]= 5 #1,1,1,1--1, #2,1,1,, #1,2,1 #1,1,2 #2,2


        for i in range(5, n+1):

            dp[i] = dp[i-1] +dp[i-2]

        return dp[n]
