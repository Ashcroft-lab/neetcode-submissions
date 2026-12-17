# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        # sol 1
        # find all parents of q and q then catch the common
        if p.val < q.val:
            ls, rs = p, q
        else:
            ls, rs = q, p
        
        par = root
        
        while par:
            if par.val < ls.val and par.val < rs.val:
                par = par.right
            elif par.val > ls.val and par.val > rs.val:
                par = par.left
            else:
                return par
        return root