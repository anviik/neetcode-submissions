class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort()
        def dp(cur, start):
            if sum(cur) == target:
                res.append(cur.copy())
                return 
            for i in range(start, len(candidates)):
                if start < i and candidates[i] == candidates[i-1]:
                    continue
                if sum(cur) + candidates[i] > target:
                    break
                cur.append(candidates[i])
                dp(cur, i+1)
                cur.pop()
            
        dp([], 0)
        return res

            
