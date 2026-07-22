class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        newarr = sorted(nums)
        for num in range(len(nums)):
            if num > 0:
                if newarr[num] == newarr[num - 1]:
                    continue
            l = num + 1
            r = len(newarr) - 1
            while r > l:
                ans = newarr[num] + newarr[l] + newarr[r]
                if ans > 0:
                    r -= 1
                if ans < 0:
                    l += 1
                if ans == 0:
                    res.append([newarr[num], newarr[r], newarr[l]]) 
                    l += 1
                    while newarr[l] == newarr[l-1] and r > l:
                        l += 1
        return res

        




            
        