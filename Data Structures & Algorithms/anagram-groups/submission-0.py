class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for word in strs:
            key = ''.join(sorted(word))  # Sort characters to form the anagram key
            res[key].append(word)        # Group anagrams under that key

        return list(res.values())
        
        