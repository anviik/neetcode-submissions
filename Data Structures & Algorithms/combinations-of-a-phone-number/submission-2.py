class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if not digits:
            return []
        nums = {2:"abc", 3:"def", 4:"ghi", 5:"jkl", 6:"mno", 7:"pqrs", 8:"tuv", 9:"wxyz"}
        res = []
        def dp(cur, i):
            if len(cur) == len(digits):
                res.append("".join(cur))
                return 
            for letter in nums[int(digits[i])]:
                cur.append(letter)
                dp(cur, i+1)
                cur.pop()
        dp([], 0)
        return res