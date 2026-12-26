class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        
       
        row = len(grid)
        col = len(grid[0])

        directions=[(1,0), (0,1),(-1,0), (0,-1)]

        visited = set()
        '''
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
        '''
        que = deque()


        for i in range(row):

            for j in range(col):

                if grid[i][j]==0:



                    que.append([i, j,0])

        
        while que:

            currx, curry, dist = que.popleft()

            for x, y in directions:

                newx, newy = x+currx, y+curry

                if 0<=newx<row and 0<=newy<col and grid[newx][newy]!=-1:

                    if 1+dist < grid[newx][newy]:

                        grid[newx][newy]= 1+ dist

                        que.append([newx, newy, 1+dist])




        
