class Solution:
    def isAnagram(self, s: str, t: str) -> bool:


      seenS={}
      seenT={}

      if len(s) != len(t):
        return False

      for c in s :
        if c in seenS:
            seenS[c]+=1
        else:
            seenS[c]=0
      for c in t :
        if c in seenT:
            seenT[c]+=1
        else:
            seenT[c]=0  


      if seenS!=seenT:
        return False
      else:
         return True             

