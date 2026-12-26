class Solution:
    def solve(self, board: List[List[str]]) -> None:


        rows = len(board)

        columns = len(board[0])

        directions =[(0,1), (0,-1), (1,0), (-1,0)]

        def capture(r,c):

            if not (0<=r<rows and 0<=c<columns):

                return

            if board[r][c]!='O':

                return

            board[r][c] ='T'

            for dr, dc in directions:

                newr= r+dr

                newc= c+dc

                capture(newr, newc)




        for r in range(rows):

            if board[r][0] == 'O':

                capture(r, 0)

            if board[r][columns-1] =='O':

                capture(r, columns-1)

        for c in range(columns):

            if board[0][c] =='O':

                capture(0, c)

            if board[rows-1][c] =='O':

                capture(rows-1, c)

        for r in range(0, rows):

            for c in range(0, columns):

                if board[r][c] =='O':

                    board[r][c] = 'X'

                if board[r][c] == 'T':

                    board[r][c] = 'O'
