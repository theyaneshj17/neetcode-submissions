from typing import List

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:

        rows = len(grid)
        columns = len(grid[0])
        directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

        def dfs(r, c):
            if not (0 <= r < rows and 0 <= c < columns) or grid[r][c] == 0:
                return 0

            grid[r][c] = 0  # mark as visited
            area = 1  # count current cell

            for dr, dc in directions:
                area += dfs(r + dr, c + dc)

            return area

        res = 0
        for r in range(rows):
            for c in range(columns):
                if grid[r][c] == 1:  # not '1'
                    val = dfs(r, c)
                    res = max(res, val)

        return res
