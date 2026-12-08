class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        # sort all intervals
        intervals.sort(key=lambda x : x[0])
        curr = intervals[0]
        ret = []

        #
        for interval in intervals[1:]:
            if curr[-1] < interval[0] or curr[0] > interval[-1]: # no overlap
                ret.append(curr)
                curr = interval
            else:
                curr[-1] = max(curr[-1], interval[-1])
                curr[0] = min(curr[0], interval[0])
        ret.append(curr)
        return ret
        
