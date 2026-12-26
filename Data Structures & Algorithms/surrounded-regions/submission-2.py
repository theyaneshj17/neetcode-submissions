class Solution:
    def solve(self, board: List[List[str]]) -> None:
        

        row = len(board)

        col = len(board[0])

        track =[[0 for _ in range(col)] for _ in range(row)]


        #Check if any '0' near borders as we know if near borders it can't be surrounded by x , so it is safe.

        trackque = deque()
        for i in range(row):

            if board[i][0]=='O':

                track[i][0]=1

                trackque.append((i, 0))

            if board[i][col-1]=='O':

                track[i][col-1]=1

                trackque.append((i, col-1))

        for j in range(col):

            if board[0][j]=='O':

                track[0][j]=1

                trackque.append((0,j))

            if board[row-1][j]=='O':

                track[row-1][j]=1

                trackque.append((row-1, j))

        directions =[(0,1), (1,0), (0,-1), (-1, 0)]

        visited = set()

        while trackque:

            currx, curry = trackque.popleft()

            if (currx, curry) in visited:
                continue

            visited.add((currx, curry))

            for x, y in directions:

                newx, newy = x+currx, y+curry

                if 0<=newx<row and 0<=newy<col and board[newx][newy]=='O':

                    trackque.append((newx, newy))

                    track[newx][newy]=1

       

        for i in range(row):

            for j in range(col):

                if track[i][j]==1:

                    board[i][j]="O"

                else:

                    board[i][j]="X"

