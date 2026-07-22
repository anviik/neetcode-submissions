class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        newset = set(nums)
        longest = 1
        for val in newset:
            if val - 1 not in newset:
                length = 1
                while (val + length) in newset:
                    length += 1
                    longest = max(longest, length)
        return longest 



