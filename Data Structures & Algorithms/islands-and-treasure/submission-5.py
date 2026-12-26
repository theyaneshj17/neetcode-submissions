class Solution:
    def islandsAndTreasure(self, grid):
        row, col = len(grid), len(grid[0])
        directions = [(1,0),(0,1),(-1,0),(0,-1)]
        visited = set()
        que = deque()

        # push ALL gates at once
        for i in range(row):
            for j in range(col):
                if grid[i][j] == 0:
                    que.append([i, j])
                    visited.add((i, j))

        while que:
            r, c = que.popleft()
            for x, y in directions:
                nr, nc = x+r, y+c
                if 0<=nr<row and 0<=nc<col and (nr,nc) not in visited and grid[nr][nc] != -1:
                    visited.add((nr, nc))
                    grid[nr][nc] = grid[r][c] + 1
                    que.append([nr, nc])

        
