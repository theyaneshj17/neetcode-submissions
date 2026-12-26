class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:

        intervals.sort()

        res =[]
        count =0
        for i in range(len(intervals)):

            if i+1 < len(intervals) and intervals[i][1] <=intervals[i+1][0]:
                res.append(intervals[i])

            else:
                if i+1 < len(intervals):
                    min1 = min(intervals[i][0], intervals[i+1][0])
                    max1 = min(intervals[i][1], intervals[i+1][1])
                    intervals[i+1] =[min1, max1]
                    count+=1
        res.append(intervals[i])
        return count
        