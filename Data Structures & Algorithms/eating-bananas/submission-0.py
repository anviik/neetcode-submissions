class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r = max(piles)
        l = 1
        res = ((r+l)//2)
        while r >= l:
            total = 0
            m = ((r+l)//2)
            for i in range(len(piles)):
                total += math.ceil(piles[i] / m)
            if total <= h:
                r = m - 1
                res = m
            else:
                l = m + 1
        return res