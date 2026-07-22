class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
    
        def dp(cur, start):
            res.append(cur.copy())
            for i in range(start, len(nums)):
                if start < i and nums[i] == nums[i-1]:
                    continue
                cur.append(nums[i])
                dp(cur, i+1)
                cur.pop()
        dp([],0)
        return res
                
