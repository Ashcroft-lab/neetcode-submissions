# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        
        def path_max(node, single, total):
            if not node:
                return (float("-inf"), float("-inf"))


            ls, lt = path_max(node.left, single, total)
            rs, rt = path_max(node.right, single, total)

            single_res = max( node.val, node.val + ls, node.val + rs)
            total_res = max(single_res, ls + rs + node.val, lt, rt)
            return (single_res, total_res)

        return max(path_max(root, float("-inf"), float("-inf")))



            # single = max(node.val+single, node.val)
            # circle = max()
            
            