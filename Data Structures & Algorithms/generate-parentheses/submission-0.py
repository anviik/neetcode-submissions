class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        def bt(cur, o, c):
            if len(cur) == n*2:
                res.append("".join(cur))
                return 
            if o < n:
                cur.append("(")
                bt(cur, o+1, c)
                cur.pop()
            if o > c:
                cur.append(")")
                bt(cur, o, c+1)
                cur.pop()
        bt([], 0, 0)
        return res