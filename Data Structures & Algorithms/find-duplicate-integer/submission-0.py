class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        vals = Counter(nums)
        for index, val in vals.items():
            if val > 1:
                return index
        return None
        
        