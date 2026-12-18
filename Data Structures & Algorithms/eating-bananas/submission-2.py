import math

class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        lowerBound = 1
        upperBound = max(piles)
        ks = range(lowerBound, upperBound+1)
        left = 0
        right = len(ks) - 1
        lastK = 0
        while left <= right:
            midpoint = (left + right) // 2
            hPrime = sum([max(1, math.ceil(pile / ks[midpoint])) for pile in piles])
            if hPrime > h:
                left = midpoint + 1
            elif hPrime <= h:
                lastK = ks[midpoint]
                right = midpoint - 1
        return lastK