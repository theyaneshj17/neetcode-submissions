class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        

        row = len(grid)
        col = len(grid[0])

        directions=[(1,0), (0,1),(-1,0), (0,-1)]

        visited = set()

        def dfs(r,c,dist):

            if not(0<=r<row and 0<=c<col):
                return

            if grid[r][c]==-1:
                return
            
            if dist <= grid[r][c]:
                grid[r][c]= dist


                for x, y in directions:

                    newx, newy= x+r, y+c

                    dfs(newx, newy, 1 + dist)




        for i in range(row):

            for j in range(col):

                if grid[i][j]==0:

                    dfs(i,j,0)

        
