class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        rows = len(heights)

        columns = len(heights[0])

        pacific = set()

        atlantic = set()

        directions =[(0,1), (1,0), (0,-1), (-1, 0)]

        def dfs (r,c, ocean, prevheight):

            if not (0<=r< rows and 0<=c< columns):

                return

            if heights[r][c]<  prevheight:

                return

            if ocean =='pacific':

                if (r,c) in pacific:

                    return

                pacific.add((r,c))

            if ocean =='atlantic':

                if (r,c) in atlantic:

                    return

                atlantic.add((r,c))  
                
            for dr, dc in directions:

                newr = r+dr

                newc = c+dc


                dfs(newr, newc,ocean, heights[r][c])

                     


        for  c in range(columns):

            dfs (0, c,'pacific',heights[0][c])

            dfs (rows-1, c, 'atlantic',heights[rows-1][c])


        for r in range(rows):

            dfs (r, 0, 'pacific', heights[r][0])

            dfs (r, columns-1, 'atlantic', heights[r][columns-1])

        res =[]

        print(pacific)

        print(atlantic)
        
        for r, c in pacific:

            if (r, c) in atlantic:

                res.append([r,c])

        return res




