class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        #There could be multiple rotten fruits too

        row = len(grid)

        col = len(grid[0])

        que = deque()

        count=0

        for i in range(row):

            for j in range(col):

                if grid[i][j]==2:

                    que.append((i,j,0))

                elif grid[i][j]==1:

                    count+=1

        directions =[(1,0), (0,1), (-1,0), (0,-1)]

        visited = set()

        maxtime = 0
        while que:

            x, y, time = que.popleft()

            maxtime = max(time, maxtime)


            currx, curry=x, y

            for r, c in directions:

                newx, newy = r+currx, c+curry

                if 0<=newx<row and 0<=newy<col  and grid[newx][newy]==1:

                    grid[newx][newy]=0

                    que.append((newx, newy, time+1))

                    count-=1

            
        if count ==0:

            return maxtime

        else:

            return -1






        
        