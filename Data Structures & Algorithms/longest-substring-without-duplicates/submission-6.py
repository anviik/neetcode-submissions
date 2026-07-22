class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        val = 0
        nums = set()
        for r in range(len(s)):
            while s[r] in nums:
                nums.remove(s[l])
                l += 1
            nums.add(s[r])
            val = max(val, r-l + 1)
        return val


        