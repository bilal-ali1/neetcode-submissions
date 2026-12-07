class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set()
        # go through entire list, adding them to a set
        for num in nums:
            numSet.add(num)
        # then go through again, marking elements as starts of intervals or not
        starts = []
        for num in numSet:
            if (num - 1) not in numSet:
                starts.append(num)
        # then for each start, calculate the sequence length
        longestSequence = 0
        print(starts)
        for start in starts:
            curr = start
            sequence = 1
            while curr + 1 in numSet:
                sequence += 1
                curr += 1
            longestSequence = max(sequence, longestSequence)
        return longestSequence
                