class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        rows = len(text1) 
        cols = len(text2)

        T=[]
     
        for i in range(rows+1):
            row = [] 
            for j in range(cols+1):
                row.append(0) 
            T.append(row) 


        for r in range(1,rows+1):

            for c in range(1, cols+1):

                if text1[r-1] == text2[c-1]:

                    T[r][c] = 1 + T[r-1][c-1]

                else:

                    T[r][c] = max(T[r][c-1], T[r-1][c])

        return T[r][c] 