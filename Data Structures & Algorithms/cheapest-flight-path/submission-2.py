class Solution:
    def findCheapestPrice(self, n, flights, src, dst, k):
        dist = [float('inf')] * n
        dist[src] = 0

        for i in range(k + 1):          # exactly k+1 rounds
            temp = dist.copy()           # snapshot BEFORE this round

            for u, v, price in flights:
                if dist[u] + price < temp[v]:
                    temp[v] = dist[u] + price

            dist = temp                  # update after full round

        return dist[dst] if dist[dst] != float('inf') else -1