class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = defaultdict(list)

        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)


        track =set()

        def dfs(node):

            if node in track:
                return

            track.add(node)

            for neigh in adj[node]:
                if neigh not in track:
                    dfs(neigh)

        count=0
        for i in range(n):
            if i not in track:
                count+=1
                dfs(i)

        return count
        