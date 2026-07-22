class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        vals = [0] * (len(nums) + 1)

        for i in range(len(nums)):
            vals[nums[i]] += 1
            if vals[nums[i]] > 1:
                return nums[i]
        return nums[i]



        