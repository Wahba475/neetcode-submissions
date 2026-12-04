class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:


       
       L=0
       R=0
       seen=set()
       max_len=0
       while R < len(s):
          if s[R] not in seen :
            seen.add(s[R])
            max_len=max(max_len,len(seen))
            R=R+1
          else:
            seen.remove(s[L])
            L+=1  
       return  max_len    


        