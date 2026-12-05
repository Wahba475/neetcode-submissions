class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        count={}
        max_freq=0
        window=0
        need=0
        out=0
        l=0
        r=0

        while r < len(s):
            if s[r] not in count:
                count[s[r]]=1
            else:
                count[s[r]]+=1
            r+=1    
            window=r-l 
            max_freq=max(count.values())
            need=window -max_freq
            if need <=k:
                out+=1
            else:
                count[s[l]]-=1
                l+=1
               
        return out                  
                    
        