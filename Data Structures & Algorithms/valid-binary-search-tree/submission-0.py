# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        high=float(math.inf)
        low=float(-math.inf)


        def DFS(root,low,high):

           if root is None:
              return True
        
           if root.val <= low or root.val >= high:
            return False


           left=DFS(root.left,low,root.val)
           right=DFS(root.right,root.val,high)

         
           return left and right
        return DFS(root,low,high)