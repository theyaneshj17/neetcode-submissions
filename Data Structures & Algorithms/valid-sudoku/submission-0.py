class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        rows = len(board)

        columns = len(board[0])

        #Row Check

        for i in range(rows):

            #Each row, check duplicate in columns or not

            seen = set()

            for j in range(columns):

                if board[i][j] in seen:

                    return False

                elif board[i][j] !='.':

                    seen.add(board[i][j])

        
        #Column Check


        for j in range(columns):

            seen = set()

            for i in range(rows):

                if board[i][j] in seen:

                    return False

                elif board[i][j] !='.':

                    seen.add(board[i][j])


        #Check each board

        starts =[(0,0), (0,3), (0,6),
        (3,0), (3,3), (3,6),
        (6,0), (6,3), (6,6)
        
        ]

        for x, y in starts:

            seen = set()

            for row in range(x, x+3):

                for col in range(y, y+3):

                    if board[row][col] in seen:

                        return False

                    elif board[row][col] != '.':

                        seen.add(board[row][col])

        return True


        