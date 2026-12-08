class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals = sorted(intervals)
        print(intervals)
        curr = intervals[0]
        numRemovals = 0
        for interval in intervals[1:]:
            if curr[-1] > interval[0]:
                # remove interval (just move past it)
                numRemovals += 1
                if interval[-1] < curr[-1]:
                    curr = interval
            else: # no overlap
                curr = interval
        return numRemovals
