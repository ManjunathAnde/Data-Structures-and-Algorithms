# Problem: Invert Binary Tree
# Date: 21 Sep 2026

# Approach: Recursively traverse the tree. At every node, swap the left and right children.
# Then recursively call the same function on the left and right subtrees.
# Base case: if the node is None, return None immediately.

# Time: O(n) - every node is visited exactly once
# Space: O(h) - recursive call stack, h is height of tree. O(log n) balanced, O(n) worst case skewed tree.

# Mental model: Go to each person in the family tree and swap their left and right children.
# Keep doing this recursively until there is no person left (None). 
# The constraint is one root, and each node has at most two children.

class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        if root is None: #No root/node exists
            return None
        root.left, root.right = root.right, root.left #Swapping children
        self.invertTree(root.left) #Recursively call on left and right children
        self.invertTree(root.right)
        return root #Return 

'''return None only executes when the function receives None -- at the leaf level when there are no more children. That's the recursion stopping condition.
return root executes after BOTH recursive calls have fully completed and returned. 
So the order is:
Swap at current node
Go all the way down the left subtree, hitting return None at every dead end
Go all the way down the right subtree, hitting return None at every dead end
Only THEN does return root execute at the current level
The very last return root is executed at the root node of the entire overall tree'''