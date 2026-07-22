class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {')':'(', '}':'{', ']':'['}

        res = []
        for i in s:
            if i in brackets.values():
                res.append(i)
            elif i in brackets:
                if not res or res[-1]  != brackets[i]:
                    return False
                res.pop()
        return len(res) == 0 
