class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        # exactly one path btw each point, tree
        # Minimum spanning tree
        minheap =[]

        heapq.heappush(minheap, (0, 0)) #cost, indiceis

        total =0

        visited = set()

        while minheap:

            cost, idx = heapq.heappop(minheap)

            if idx in visited:

                continue
            
            visited.add(idx)

            total +=cost

            for j in range(len(points)):

                if j not in visited:

                    x1, y1 = points[idx]

                    x2, y2 = points[j]

                    distance = abs(x1-x2)+abs(y1-y2)

                    heapq.heappush(minheap, (distance, j))

        return total



        