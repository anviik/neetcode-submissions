class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l = 0
        r = len(heights) - 1
        maxheight = 0
        while r > l:
            height = min(heights[r], heights[l]) * (r-l)
            maxheight = max(height, maxheight)

            if heights[r] > heights[l]:
                l += 1
            else:
                r -= 1
        return maxheight
            

            




        