class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None
'''A binary search tree is a binary tree in which all nodes in the left subtree are smaller 
than the absolute node and bigger in the righ subtree.'''

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        while root:
            if root.val>p.val and root.val>q.val:
                root=root.left
            elif root.val<p.val and root.val<q.val:
                root=root.right
            else:
                return root
