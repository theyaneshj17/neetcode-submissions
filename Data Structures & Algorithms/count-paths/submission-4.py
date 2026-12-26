class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        dp=[]

        for  i in range(m+1):

            row=[]
            
            for j in range(n+1):

                row.append(-1)

            dp.append(row)

            
        
        
        def dfs (r, c):

            if r == m and c == n:

                return 1
            
            if r > m or c > n:

                return 0

            if dp[r][c]!=-1:

                return dp[r][c]

            dp[r][c] = dfs(r+1, c) + dfs(r, c+1)

            return dp[r][c]

        return dfs(1,1)

