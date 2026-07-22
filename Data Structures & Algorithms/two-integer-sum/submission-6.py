class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        newmap = {}
        for index, val in enumerate(nums):
            ans = target - val
            if ans in newmap:
                return [newmap[ans], index]
            newmap[val] = index
        