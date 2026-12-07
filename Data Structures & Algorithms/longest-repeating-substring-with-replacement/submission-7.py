class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # advance Right pointer, keeping track of frequencies
        # when # of replacements is equal to k, max length is 
        # length of subarray
        # then move left pointer to right and start new subsequence
        freqDict = {}
        r, l = 0, 0
        replacements = 0
        maxLen = 0
        while r < len(s):
            # first element in subsequence
            freqDict[s[r]] = freqDict.get(s[r], 0) + 1
            replacements = ((r - l) + 1) - max(freqDict.values())
            while replacements > k:
                freqDict[s[l]] -= 1
                l += 1
                replacements = ((r - l) + 1) - max(freqDict.values())
            maxLen = max((r - l) + 1, maxLen)
            r += 1
        return maxLen
            
