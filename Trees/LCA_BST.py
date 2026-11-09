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

'''LCA is the lowest common node at which both p and q split
Approach: Start from absolute root, go left if both p,q are smaller and 
right if both p,q are bigger than current root
Then acc to movement, next node becomes the root.

If there is a point, where both p and q are not agreeing to same-side movement, 
that is where they are splitting--LCA. Or, if the current root itself is one of p or q, 
that becomes their LCA {For this problem, every node is a root and descendant of itself}'''