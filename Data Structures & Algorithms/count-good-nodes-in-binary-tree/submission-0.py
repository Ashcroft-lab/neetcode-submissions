# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        if not root:
            return 0

        def dfs(node, maxi):
            if not node:
                return 0
            flag = 0
            if node.val >= maxi:
                maxi = node.val
                flag = 1
            return flag + dfs(node.left, maxi) + dfs(node.right, maxi)
            
        return dfs(root, root.val) 
