class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:

        adjmap ={i:[] for i in range(n)}

        for u,v, w in flights:

            adjmap[u].append((v, w))


        heap =[[0, src, 0]]

        visited ={}

        while heap:

            cost, city, stops = heapq.heappop(heap)

            if city == dst:

                return cost

            if city in visited and visited[city] <= stops:

                continue


            visited[city] = stops

            if stops <=k:

                 for neigh, price in adjmap[city]:

                    heapq.heappush(heap, (cost+price, neigh, stops+1))


        return -1


            




        