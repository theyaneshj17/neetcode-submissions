class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adjmap ={i:[] for i in range(n)}

        for n1, n2 in edges:
            adjmap[n1].append(n2)
            adjmap[n2].append(n1)

        track = {}


        def dfs(node):

            for neigh in adjmap[node]:

                if neigh not in track:

                    track[neigh] = True

                    dfs(neigh)
        res =0

        for i in range(n):

            if i not in track:

                track[i] = True

                dfs(i)

                res+=1
        return res




        