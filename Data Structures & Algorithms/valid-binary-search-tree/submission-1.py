# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        ls = []

        def traverse(node):
            if not node:
                return
            traverse(node.left)
            ls.append(node.val)
            traverse(node.right)

        traverse(root)
        for i in range(1, len(ls)):
            if ls[i] <= ls[i-1]:
                return False
        return True
        
        
        # ls = rs = None
        # if root.left:
        #     ls = 

        # def validity(node: TreeNode | None, par: TreeNode| None, is_left: bool):
        #         if not node:
        #             return True
        #         if is_left:
        #             return (node.val < par.val) and validity(node.left, node, True) and validity(node.right, node, False)

        #         else :
        #             return (node.val > par.val) and validity(node.right, node, False) and validity(node.left, node, True)
            

        # return validity(root.left, root, True) and validity(root.right, root, False)




