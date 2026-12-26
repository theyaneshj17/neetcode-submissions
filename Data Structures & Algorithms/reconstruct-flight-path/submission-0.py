class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        

        adj = defaultdict(list)

        for u,v in tickets:
            adj[u].append(v)

        
        for key in adj:
            adj[key].sort()

        
        result=[]

        def dfs(node):

            while adj[node]:
                neigh = adj[node].pop(0)
                dfs(neigh)

            result.append(node)

        dfs('JFK')

        return result[::-1]