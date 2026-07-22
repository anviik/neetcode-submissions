class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        count1 = Counter(s1)
        count2 = Counter(s2[:len(s1)])

        if count1 == count2:
            return True

        l = 0
        r = len(s1) 

        for i in range(len(s1), len(s2)):
            count2[s2[i]] += 1        # Add the new character
            count2[s2[i - len(s1)]] -= 1
            if count1 == count2:
                return True
        
        return False

        


        