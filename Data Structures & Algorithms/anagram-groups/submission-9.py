class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #group similar strings

        dicty = {}

        for i in strs:
            s = "".join(sorted(i))

            if s not in dicty:
                dicty[s] = []
            
            dicty[s].append(i)
        
        return list(dicty.values())