class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dicty = {}

        for i in s:
            dicty[i] = dicty.get(i, 0) + 1
        
        for i in t:
            if i in dicty:
                dicty[i] -= 1

                if dicty[i] < 0:
                    return False
            
            else:
                return False
        
        for i in s:
            if dicty[i] != 0:
                return False
        
        return True