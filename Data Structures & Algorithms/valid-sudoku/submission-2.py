class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        row = len(board)

        col = len(board[0])

        

        for i in range(row):
            hashmap={}
            for j in range(col):
                if board[i][j]!="." and board[i][j] in hashmap:
                    return False
                hashmap[board[i][j]] =1
        
        for j in range(col):
            hashmap={}
            for i in range(row):
                if board[i][j]!="." and board[i][j] in hashmap:
                    return False
                hashmap[board[i][j]] =1

        start =[(0,0),(0,3),(0,6),
                (3,0),(3,3),(3,6),
                (6,0),(6,3),(6,6)]
           

        for x, y in start:
            hashmap={}
            curx = x
            cury = y
            i=0
            j=0
            for i in range(0,3):
                for j in range(0,3):
            
        
                    newx= curx+i
                    newy= cury+j
                    if board[newx][newy]!="." and board[newx][newy] in hashmap:
                        return False
                    hashmap[board[newx][newy]] =1



        return True
     