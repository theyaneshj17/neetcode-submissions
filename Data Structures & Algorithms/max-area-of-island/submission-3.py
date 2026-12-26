class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        

        row = len(grid)

        col = len(grid[0])



        def dfs(r,c):

            if not(0<=r<row and 0<=c<col):
                return 0

            if not(grid[r][c]==1):
                return 0

            grid[r][c]=0

            

            return  1 + dfs(r+1, c) + dfs(r-1, c) + dfs(r,c+1)+ dfs(r, c-1)

        maxcount=0

        for i in range(row):

            for j in range(col):

                if grid[i][j] ==1:

                    

                    current_count = dfs(i,j)

                    maxcount = max(maxcount, current_count)

        return maxcount