class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        """
        Each word is a row, each letter position is a column.

                 col  0  1  2  3
        row 0         b  a  t
        row 1         b  a  g
        row 2         b  a  n  k

        Visit order: all rows of column 0, then column 1, and so on.
            1  4  7
            2  5  8
            3  6  9

        Stop when a word has no letter in this column,
        or its letter is different.
        """
        result = []

        for col in range(len(strs[0])):
            current = strs[0][col]              # letter to match

            for row in range(1, len(strs)):
                word = strs[row]
                if col >= len(word) or word[col] != current:
                    return "".join(result)

            result.append(current)              # every word matched

        return "".join(result)                  # all of strs[0] is the prefix