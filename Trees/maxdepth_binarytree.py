# Problem: Maximum Depth of Binary Tree 

# Approach: Recursion, bottom-up. Base case: return 0.
#   Ask left subtree its depth, ask right subtree its depth,
#   return 1 (myself) + the bigger of the two.
# Time: O(n) 
# Space: O(h) 

# Mental model: Movie theater in the dark. I want my row number,
#   so I ask the person in front of me. They ask the person in front
#   of them, all the way to the front row, who says "1".
#   Answers travel back: each person adds 1 to what they heard.
#   Nobody keeps a counter - the +1 at each level IS the counter,
#   and it rides back up through the return values.
#   In a tree, each person asks TWO people (left and right)
#   and takes the bigger answer. Empty seat (None) = 0.


#  Inside a class, call self.maxDepth(...), not maxDepth(...)

class Solution:
    def maxDepth(self, root):
        if root is None:
            return 0
        left_depth = self.maxDepth(root.left)
        right_depth = self.maxDepth(root.right)
        return 1 + max(left_depth, right_depth)