class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        memo ={}
        target = sum(nums) / 2
        def helper(i, total):
            if total == target: return True
            if total > target: return False
            if i == len(nums): return False
            if (i, total) in memo: return memo[(i, total)]
            add  = helper(i + 1, total + nums[i])
            skip = helper(i + 1, total)
            memo[(i, total)] = add or skip
            return memo[(i, total)]   
        return  helper(0,0)                 