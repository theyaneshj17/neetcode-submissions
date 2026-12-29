r"""
RANGE SUM QUERY 2D (Medium, Arrays, Prefix Sum)

================ 1. PROBLEM ================
Given a matrix, answer MANY questions:
"What is the sum of this rectangle?"
(row1, col1) = top-left, (row2, col2) = bottom-right
Each question must take O(1).

================ 2. HOW TO APPROACH ================
Slow way: add every box for every question.
Question to ask: many queries, same data?
-> compute something ONCE, reuse it.

p[r][c] = sum of the rectangle from (0,0) to (r,c)

matrix          p
1  2  3         1   3   6
4  5  6         5   12  21
7  8  9         12  27  45

================ 3. BUILDING p ================
Four cases:

corner        p[0][0] = matrix[0][0]
first row     left + value
first column  above + value
all others    above + left - overlap + value

Fill p[1][1]:
above = 3   (1+2)
left  = 5   (1+4)
overlap = 1 (counted in both)
value = 5
3 + 5 - 1 + 5 = 12

Fill p[2][2]:
above = 21, left = 27, overlap = 12, value = 9
21 + 27 - 12 + 9 = 45

================ 4. ANSWERING A QUERY ================
whole - top - left + corner

whole  = p[row2][col2]
top    = p[row1-1][col2]
left   = p[row2][col1-1]
corner = p[row1-1][col1-1]

Memory trick: top changes the ROW to row1-1,
left changes the COLUMN to col1-1,
corner changes BOTH.

================ 5. WHY + CORNER (double counting) ========
C  A  A
B  X  X
B  X  X

top  removes C A A
left removes C B B
C was removed TWICE, so add it back once.

================ 6. EXAMPLES ON THE 3x3 ================
A) middle block (1,1)-(2,2)
   45 - 6 - 12 + 1 = 28          (5+6+8+9)

B) starts at (0,0): (0,0)-(1,1)
   nothing above, nothing left
   12                            (1+2+4+5)

C) touches the top: (0,1)-(2,2)
   only cut left: 45 - 12 = 33

D) touches the left: (1,0)-(2,2)
   only cut top: 45 - 6 = 39

E) one box: (1,1)-(1,1)
   12 - 3 - 5 + 1 = 5

F) part of the last row: (2,1)-(2,2)
   45 - 21 - 12 + 5 = 17         (8+9)

================ 7. NOT A SQUARE (2 x 3) ================
matrix          p
2  0  1         2   2   3
3  4  5         5   9   15

query (1,1)-(1,2): 15 - 3 - 5 + 2 = 9    (4+5)

================ 8. BOUNDARIES ================
row1 = 0 -> nothing above, skip top
col1 = 0 -> nothing left, skip left
corner only if BOTH are greater than 0
p[-1] does not crash in Python. It reads the LAST row,
so the answer is silently wrong.

================ 9. WHERE I STRUGGLED ================
1. Rows and columns swapped when creating p.
   Correct: [[0]*cols for _ in range(rows)]
2. Reused row and col as loop names, lost the sizes.
3. Moved i and j together: only the diagonal filled.
4. Subtracted the overlap from matrix, not from p.
5. Put + value on a new line, so it was ignored.
6. In the query, subtracted a box INSIDE the block.
"""

from typing import List


class NumMatrix:

    def __init__(self, matrix: List[List[int]]):
        rows, cols = len(matrix), len(matrix[0])
        p = [[0] * cols for _ in range(rows)]
        p[0][0] = matrix[0][0]

        for c in range(1, cols):
            p[0][c] = p[0][c-1] + matrix[0][c]

        for r in range(1, rows):
            p[r][0] = p[r-1][0] + matrix[r][0]

        for r in range(1, rows):
            for c in range(1, cols):
                p[r][c] = p[r-1][c] + p[r][c-1] - p[r-1][c-1] + matrix[r][c]

        self.p = p

    def sumRegion(self, row1: int, col1: int, row2: int, col2: int) -> int:
        p = self.p
        total = p[row2][col2]

        if row1 > 0:
            total -= p[row1-1][col2]
        if col1 > 0:
            total -= p[row2][col1-1]
        if row1 > 0 and col1 > 0:
            total += p[row1-1][col1-1]

        return total


r"""
================ 10. COMPLEXITY ================
build: O(rows x cols), once
query: O(1)
space: O(rows x cols)

================ 11. NEXT TIME ================
Signal: "sum of a range" + "many queries" -> prefix sum.

1. Draw a 3x3.
2. Say what one box of p means, in a sentence.
3. Fill p by hand.
4. Draw the query and shade what to cut.
5. Check: first row, first column, one box,
   whole matrix, non-square matrix.

PRACTICE FIRST: the 1D version
nums = [2, 4, 6, 8], sum from index 1 to 2.
"""

m = NumMatrix([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
print(m.sumRegion(1, 1, 2, 2))
print(m.sumRegion(0, 0, 1, 1))
print(m.sumRegion(0, 1, 2, 2))
print(m.sumRegion(1, 0, 2, 2))
print(m.sumRegion(1, 1, 1, 1))
print(m.sumRegion(2, 1, 2, 2))

n = NumMatrix([[2, 0, 1], [3, 4, 5]])
print(n.sumRegion(1, 1, 1, 2))