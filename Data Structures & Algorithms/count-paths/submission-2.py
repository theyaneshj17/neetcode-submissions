class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        def dfs (r, c):

            if r == m and c == n:

                return 1
            
            if r > m or c > n:

                return 0

            return dfs(r+1, c) + dfs(r, c+1)

        return dfs(1,1)

