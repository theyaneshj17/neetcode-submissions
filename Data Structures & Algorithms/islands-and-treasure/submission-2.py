class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:

        rows =len(grid)

        columns = len(grid[0])

        directions =[(1,0), (0,1), (0,-1), (-1,0)]
        
        track = set()

    

        from collections import deque

        srcqueue = deque()

        queue = deque()




        for r in range(rows):

            for c in range(columns):

                if grid[r][c] == 0:

                    print ('Treasure Found')

                    srcqueue.append((r,c))


        while srcqueue:

            startx, starty = srcqueue.popleft()

            queue.append((startx, starty, 0))

            while queue:



                currx, curry, dist = queue.popleft()

                for dr, dc in directions:


                    newr = currx+ dr

                    newc = curry+ dc
                    
                    if ( 0 <=newr < rows and 0 <=newc< columns) and grid[newr][newc]!=-1:

                        if not(grid[newr][newc] <= dist):


                            grid[newr][newc] = dist+1

                            queue.append((newr, newc, dist+1))

                            #track.add(newr, newc)

                    





                


        