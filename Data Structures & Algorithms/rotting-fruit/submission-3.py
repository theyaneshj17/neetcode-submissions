class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        

        #Get the possible place where rotten fruit there

        #

        rows = len(grid)

        columns = len(grid[0])


        from collections import deque

        queue = deque()

        count =0

        for r in range(rows):

            for c in range(columns):

                if grid[r][c] ==1:

                    count+=1

                if grid[r][c] ==2:

                    queue.append((r,c, 0))

        time =0

        directions =[(0,1), (1,0), (-1, 0), (0, -1)]

        if count == 0:

            return 0


        while queue:

            if count ==  0:

                return time+1


            currx, curry, dist = queue.popleft()

            time = max(time, dist)

            print(currx, curry)

            a = 0

            for dr, dc in directions:

                newr = currx + dr

                newc = curry+dc
                print("newr, newc")
                print(newr, newc)

                if (0<=newr<rows and 0<=newc<columns and grid[newr][newc] == 1):

                    grid[newr][newc] = 2

                    count-=1

                    queue.append((newr, newc, dist+1))

                    #a =1

            #time+=a

            print('time: ' , time)

            print(grid)

        return -1


