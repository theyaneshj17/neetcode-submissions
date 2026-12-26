class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        
        res =[]

        intervals.sort()

        for i in range(len(intervals)):

            if i+1 < len(intervals) and intervals[i][1] < intervals[i+1][0]:
                res.append(intervals[i])

            else:
                if i+1 < len(intervals):
                    min1 = min (intervals[i][0], intervals[i+1][0])
                    max1 = max (intervals[i][1], intervals[i+1][1])
                    intervals[i+1]=[min1, max1]
        res.append(intervals[i])
        return res