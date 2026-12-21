# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True

        q = deque([(root, float("-inf"), float("inf"))])
        while q:
            node, left, right = q.popleft()
            if not (left < node.val < right):
                return False
            if node.left:
                q.append((node.left, left, node.val))
            if node.right:
                q.append((node.right, node.val, right))
        return True
        # ls = []

        # def traverse(node):
        #     if not node:
        #         return
        #     traverse(node.left)
        #     ls.append(node.val)
        #     traverse(node.right)

        # traverse(root)
        # for i in range(1, len(ls)):
        #     if ls[i] <= ls[i-1]:
        #         return False
        # return True
        
        





