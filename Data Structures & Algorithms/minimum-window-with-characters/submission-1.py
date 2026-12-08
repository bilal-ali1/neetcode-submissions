class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        if s == t:
            return t
        # check if the substring has the same frequency dict as t
        tFreqDict = {}
        for char in t:
            tFreqDict[char] = tFreqDict.get(char, 0) + 1
        have = 0
        need = len(tFreqDict)
        subFreqDict = {}
        l, r = 0, 0
        ret = ""
        while r < len(s):
            subFreqDict[s[r]] = subFreqDict.get(s[r], 0) + 1
            if s[r] in tFreqDict:
                if subFreqDict[s[r]] == tFreqDict[s[r]]:
                    have += 1
                # Shorten substring until it is no longer valid
                while have == need:
                    substring = s[l : r + 1]
                    if len(ret) == 0 or len(substring) < len(ret):
                        ret = substring
                    subFreqDict[s[l]] -= 1
                    if s[l] in tFreqDict:
                        if subFreqDict[s[l]] < tFreqDict[s[l]]:
                            have -= 1
                    l += 1
            r += 1
        return ret
                

            