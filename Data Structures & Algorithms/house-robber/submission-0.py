class Solution:
    def rob(self, nums: List[int]) -> int:
        memo={}
        def helper(i):
              if i >= len(nums): return 0
              if i in memo: return memo[i]
              rob_door  = nums[i] + helper(i + 2)   # YES
              skip_door = helper(i + 1)             # NO
              memo[i] = max(rob_door, skip_door)
              return memo[i]

        return helper(0)
        