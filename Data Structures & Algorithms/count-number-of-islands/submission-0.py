class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        row =len(grid)
        col=len(grid[0])

        directions =[(1,0), (-1,0), (0,1), (0,-1)]

        track ={}

        def bfs(r, c):

            que =deque([(r, c)])
            track[(r,c)] = 1

            while que:

                currx, curry = que.popleft()

                for x, y  in directions:
                    newx = x+ currx
                    newy = y + curry

                    if (0 <=newx < row) and 0 <= newy < col and (newx, newy) not in track and grid[newx][newy] == "1":

                        track[(newx, newy)] = 1
                        grid[newx][newy] ="0"
                        que.append((newx, newy))





        island =0

        for r in range(row):
            for c in range(col):

                if grid[r][c] == "1":
                    bfs(r, c)
                    island+=1


        return island