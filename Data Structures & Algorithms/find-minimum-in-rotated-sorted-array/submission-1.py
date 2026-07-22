class Solution:
    def findMin(self, nums: List[int]) -> int:
        l = 0
        r = len(nums) -1
        num = float('inf')

        while r > l:
            mid = ((l+r)//2)
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        num = min(num, nums[l])
        return num 