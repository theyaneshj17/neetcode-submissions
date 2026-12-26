class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        

        q= deque()#indices
        l=0
        r=0

        a=[]

        result=[]
        '''
        for i in range(len(nums)):

            heapq.heappush(a, (-nums[i], i))

            while a[0][1] < i - k +1:

                heapq.heappop(a)


            if i >= k-1:

                result.append(a[0][0]* -1)

        return result
        '''

        for i in range(len(nums)):

            

            if q and q[0] < i-k+1:

                q.popleft()

            while q and nums[q[-1]] < nums[i]:

                q.pop()

            q.append(i)

            if i >=k-1:

                result.append(nums[q[0]])


        return result





