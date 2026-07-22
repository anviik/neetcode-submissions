class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        vals = {}
        l = 0
        maxval = 0
        total = 0

        for r in range(len(s)):
            vals[s[r]] = vals.get(s[r], 0) + 1
            maxval = max(maxval, vals[s[r]])

            # If more than k characters need to be replaced, shrink window
            if (r - l + 1) - maxval > k:
                vals[s[l]] -= 1
                l += 1

            total = max(total, r - l + 1)

        return total
    

