class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:

        #que = deque([k])

        minheap=[]

        heapq.heappush(minheap, (0, k))

        visited = set()


        adj =defaultdict(list)

    

        for u,v,cost in times:

            adj[u].append((v, cost)) #since directed graph

        dist =[float('inf')]*(n+1)

        dist[k]=0

        while minheap:

            cost, node = heapq.heappop(minheap)

            if node not in visited:

                visited.add(node)

                for neigh, edge_cost in adj[node]:

                    if  edge_cost + dist[node] < dist[neigh]: 

                        dist[neigh] = edge_cost + dist[node]

                        heapq.heappush(minheap, (dist[neigh], neigh))

                       #minheap.append((dist[neigh], neigh))


        if len(visited)!=n:
            return -1
        else: return max(dist[1:])







        