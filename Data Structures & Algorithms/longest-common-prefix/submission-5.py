class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        ''' 
                j  0 1 2 3
            i 0# b a t
            i 1# b a g
            i 2# b a n k      

            i corresponds to each word
            j corresponds to each letters in word

            how the traversal should look like
            i need to compare first letters of each word, and second...

        Path A
            s¹  t²  a³
                s⁴  t⁵  a⁶
                s⁷  t⁸  a⁹

        or

        Path B
        s¹  t⁴  a⁷
        s²  t⁵  a⁸
        s³  t⁶  a⁹

        Path B is appproach,
        first finish all rows of first column
        then second column, finsih all rows

        How to get outer loop, all column, len(str[0])
        inner loop,s ros, correpsond len(strs)
        How can we do that:

            for j in range(len(strs[0])):
                start = 
                for i in range(len(str)):

        
        '''
        result =[]

        for j in range(len(strs[0])): #columns

            start = strs[0][j]

            for i in range(1, len(strs)):

                if j>=len(strs[i]) or start != strs[i][j]:

                    return "".join(result)

            result.append(start)

        return "".join(result)


                    




