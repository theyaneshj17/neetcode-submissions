class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        

        row = len(grid)

        col = len(grid[0])

        count=0

        directions =[(1,0), (0,1), (-1,0), (0,-1)]

        def dfs(r,c):

            if not(0<=r<row and 0<=c<col):
                return

            if not(grid[r][c]=="1"):
                return

            grid[r][c]="0"

            for x, y in directions:

                newx, newy = x+r, y+c
                

                dfs(newx, newy)

        for i in range(row):

            for j in range(col):

                if grid[i][j] =="1":

                    count+=1

                    dfs(i,j)

        return count