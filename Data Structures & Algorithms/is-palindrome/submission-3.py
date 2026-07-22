class Solution:
    def isPalindrome(self, s: str) -> bool:
        l = 0
        r = len(s) - 1
        while r > l:
            if not s[l].isalnum() and r > l:
                l += 1
                continue
            if not s[r].isalnum() and r > l:
                r -= 1
                continue
            if s[r].lower() != s[l].lower():
                return False
            r -= 1
            l += 1
        return True 