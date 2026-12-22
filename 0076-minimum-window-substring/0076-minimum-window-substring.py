class Solution:
    def minWindow(self, s: str, t: str) -> str:
        high,low,have,need=0,0,{},{}
        n=len(t)
        m=len(s)
        have=[0]*256
        need=[0]*256
        res = float('inf')
        start = -1


        def sahi(have,need):
            for i in range(256):
                if have[i] < need[i]:
                    return False
            return True

        if m<n:
            return ""
        
        for i in range(n):
            need[ord(t[i])] += 1

        for high in range(m):
            have[ord(s[high])] += 1

            while sahi(have, need):
                length = high - low + 1

                if res > length:
                    res = length
                    start = low

                have[ord(s[low])] -= 1
                low += 1

        if res == float('inf'):
            return ""

        return s[start:start + res]


        

        


