class Solution:
    def climbStairs(self, n: int) -> int:

        count=0

        def dfs(node):

            if node == n:
                return 1
            if node > n:
                return 0
            
            a =  dfs(node + 1)
            b =  dfs (node + 2)

            return a +b

        return dfs(0)

        