class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        if not n:
            return True
        
        adjmap={i:[] for i in range(n)}

        for n1, n2 in edges:
            adjmap[n1].append(n2)
            adjmap[n2].append(n1)



        track =set()
        
        def dfs(node, prev):

            if node in track:
                return False

            track.add(node)

            for j in adjmap[node]:

                if j == prev:
                    continue

                if not dfs(j,node):
                    return False

            return True

        return dfs(0, -1) and len(track) ==n