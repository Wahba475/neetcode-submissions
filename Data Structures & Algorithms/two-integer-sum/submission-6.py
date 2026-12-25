
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
    
       res=[]
       seen={}

       for i in range(len(nums)):
          
          x= target -nums[i]
          if x in seen:
            res.append(seen[x])
            res.append(i)
            break
          else:
            seen[nums[i]]=i
       return res     
       



       



        