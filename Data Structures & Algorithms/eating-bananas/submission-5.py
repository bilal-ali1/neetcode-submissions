class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        minRate, maxRate = 1, max(piles)
        ret = maxRate
        while minRate <= maxRate:
            middle = (minRate + maxRate) // 2
            timeToEat = 0
            for pile in piles:
                timeToEat += math.ceil(pile / middle)
            if timeToEat > h: # eating rate too slow
                minRate = middle + 1
            else: # see if we can decrease eating rate
                ret = middle
                maxRate = middle - 1
        return ret
