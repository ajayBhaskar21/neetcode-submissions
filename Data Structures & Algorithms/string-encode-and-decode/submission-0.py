class Solution:

    def encode(self, strs: List[str]) -> str:


        encStr = ''
        for s in strs:

            encStr += s

            encStr += '~|'
        
        return encStr

    def decode(self, s: str) -> List[str]:

        ans = []
        i = 0
        n = len(s)
        str1 = ''
        while i < n:

            if s[i] == '~' and i + 1 < n and s[i + 1] == '|':
                ans.append(str1)
                str1 = ''
                i += 2
            else:
                str1 += s[i]
                i += 1
        
        return ans


