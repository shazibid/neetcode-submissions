class Solution:

    def encode(self, strs: List[str]) -> str:
        string = ""

        for i in strs:
            string += chr(len(i))
            string += i

        return string

    def decode(self, s: str) -> List[str]:
        listy = []
        p = 0

        while p < len(s):
            length = ord(s[p])
            string = ""
            p += 1

            for i in range(length):
                string += s[p]
                p += 1
    
            listy.append(string)
        
        return listy
