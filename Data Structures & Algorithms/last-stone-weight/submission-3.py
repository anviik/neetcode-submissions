class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        maxstones = []
        for s in stones:
            heapq.heappush(maxstones, -s)

        
        while len(maxstones) > 1:
            x = -heapq.heappop(maxstones)
            y = -heapq.heappop(maxstones)
            if x != y:
                heapq.heappush(maxstones, -(x - y))
        return -maxstones[0] if maxstones else 0
        
                

        