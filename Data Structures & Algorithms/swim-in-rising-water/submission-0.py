class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:

        row = len(grid)

        column = len(grid[0])


        minheap =[]

        heapq.heappush(minheap,[grid[0][0], 0, 0] )

        max_seen_so_far =grid[0][0]

        directions =[(0,1), (1,0), (-1,0), (0,-1)]

        visited = set()

        while minheap:

            current, currx, curry = heapq.heappop(minheap)  

            if currx == row-1 and curry == column -1:

                return current

            if (currx, curry) in visited:

                continue

            visited.add((currx, curry))

            for x, y in directions:

                newx, newy= x+ currx, y+curry


                if 0<=newx< row and 0<=newy<column and (newx, newy) not in visited:

                    max_seen_so_far = max(current, grid[newx][newy])

                    heapq.heappush(minheap, (max_seen_so_far, newx, newy))

        return -1