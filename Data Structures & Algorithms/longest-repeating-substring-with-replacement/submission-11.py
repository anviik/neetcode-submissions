class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        vals = {}
        r = 0
        l = 0
        total = 0
        maxval = 0

        while r < len(s):
            vals[s[r]] = vals.get(s[r], 0) + 1
            maxval = max(maxval, vals[s[r]])

            if ((r-l+1) - maxval) > k:
                vals[s[l]] -= 1
                l += 1
           
            total = max(total, r-l+1)
            r += 1
        return total

 

