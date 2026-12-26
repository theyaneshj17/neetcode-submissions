class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        

        adjmap = defaultdict(list)

        for u,v, w in times:
            adjmap[u].append((v,w))

        heap =[(0,k)]

        visit ={}

        while heap:

            cost, node = heapq.heappop(heap)

            if node in visit:

                continue

            visit[node] = cost

            for  neigh,cost1 in adjmap[node]:

                if neigh not in visit:

                    heapq.heappush(heap, (cost1+cost, neigh) )

        
        if len(visit) <n:

            return -1

        else:

            return max(visit.values())





