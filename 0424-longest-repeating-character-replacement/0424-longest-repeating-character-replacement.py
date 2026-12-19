class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq={}
        high=0
        low=0
        res=0
   
        for high in range(0,len(s)):
            freq[s[high]] = freq.get(s[high], 0) + 1           
            wlen = high -low+1
            max_count = max(freq.values())
            diff = wlen - max_count

            while diff>k:
              freq[s[low]]-=1
              low+=1
              max_count=max(freq.values())
              wlen= high-low+1
              diff = wlen- max_count

            # diff<k or =k
            wlen = high -low +1
            res=max(res,wlen)
        return res