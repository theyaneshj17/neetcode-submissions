class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        

        #Approach, instead of think pacific reaching atlantic or viceversa
        # We see whether cell can reach pacific or not,
        # And separately check atlantic

        # THen we will check both matrix and see if both 1, then that cell can reahc both pacific and altantic

        # And also instead of dowhill, lets think of uphill,
        # Why? First row, and First col reach pacific by default
        # Now say second row, second col , like (1, 1),if we traverse in top or left, if current height is greater than
        # Say (1,1)--4, (1,0)--7, see new height 4, old 7 ; 4<7, pacific water can reach 4
        ''' 
        Normally water flows downhill:
        high → low → ocean
        But we're going backwards — starting FROM the ocean going inland:
        ocean → low → high (backwards)
        Concrete example:
        Pacific    
        ocean  →  cell(height=2) → cell(height=5) → cell(height=8)
        Normally water flows: 8 → 5 → 2 → ocean
        We traverse backwards: ocean → 2 → 5 → 8
        When going backwards from 2 to 5:

        Is 5 >= 2? YES → water CAN flow from 5 down to 2 down to ocean
        So 5 can reach Pacific ✓

        When going backwards from 5 to 8:

        Is 8 >= 5? YES → water CAN flow from 8 down to 5 down to 2 down to ocean
        So 8 can reach Pacific ✓

        The rule:
        Forward (normal):   move to neighbor if neighbor <= current (downhill)
        Backward (reverse): move to neighbor if neighbor >= current (uphill)
        '''

        row = len(heights)

        col = len(heights[0])

        pacific =[[0 for _ in range(col)] for _ in range(row)]

        atlantic =[[0 for _ in range(col)] for _ in range(row)]

        directions =[(0,1), (1, 0), (0,-1), (-1, 0)]


        pacificque = deque()

        for j in range(col):

            pacific[0][j] = 1

            pacificque.append((0,j))

        #First col

        for i in range(row):

            pacific[i][0] = 1

            pacificque.append((i,0))


        while pacificque:
            
            currx, curry = pacificque.popleft()


            for x, y in directions:

                newx, newy = x+currx, y+curry

                if 0<=newx<row and 0<=newy<col and pacific[newx][newy]==0 and heights[newx][newy]>=heights[currx][curry]:

                    pacific[newx][newy] = 1

                    pacificque.append((newx, newy))



        
        atlanticque = deque()
       
        #Last row
        for j in range(col):

            atlantic[row-1][j] = 1

            atlanticque.append((row-1,j))

        #Last col

        for i in range(row):

            atlantic[i][col-1] = 1

            atlanticque.append((i,col-1))


        while atlanticque:
            
            currx, curry = atlanticque.popleft()


            for x, y in directions:

                newx, newy = x+currx, y+curry

                if 0<=newx<row and 0<=newy<col and atlantic[newx][newy]==0 and heights[newx][newy]>=heights[currx][curry]:

                    atlantic[newx][newy] = 1

                    atlanticque.append((newx, newy))
        result=[]
        for i in range(row):
            for j in range(col):
                if pacific[i][j]==1 and atlantic[i][j]==1:
                    result.append([i,j])

        return result


        