class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(index, path, total):
            if sum(path) == target:
                res.append(path[:])
                return 

            if total > target or index >= len(nums):
                return 
            path.append(nums[index])
            dfs(index, path, total + nums[index])
            path.pop()
            dfs(index + 1, path, total)
        dfs(0, [], 0)
        return res


            
        
