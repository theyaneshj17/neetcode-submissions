class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
       
       
        adj = defaultdict(list)
        for u, v, cost in flights:
            adj[u].append([v, cost])

        dist = [[float('inf')] * (k+2) for _ in range(n)] #K stops means k+1 edges (0->1, 0 stops, 0->1->2 1 stops, 2 edges)
        
        
        dist[src][0] = 0
        minheap = [(0, 0, src)]

        while minheap:

            cost, edges, node = heapq.heappop(minheap)

            if edges > k + 1:    # First make sure, stops not greater than k+1 edges
                continue

            if node == dst:      # THEN check dst
                return cost

            for neigh, price in adj[node]:
                new_cost = cost + price
                if  edges + 1 <= k + 1 and new_cost < dist[neigh][edges+1]:
                    dist[neigh][edges+1] = new_cost
                    heapq.heappush(minheap, (new_cost, edges + 1, neigh))

        return -1