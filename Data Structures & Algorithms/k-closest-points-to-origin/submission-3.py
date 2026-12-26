class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        

        minheap =[]
        res=[]

        for i in range(len(points)):

            dist =(points[i][0] *  points[i][0]  +  points[i][1] * points[i][1]) ** 0.5
            print(dist, points[i])
            heapq.heappush(minheap,(dist, points[i]))

        for i in range(0,k):
            ele = heapq.heappop(minheap)
            res.append(ele[1])


        return res


