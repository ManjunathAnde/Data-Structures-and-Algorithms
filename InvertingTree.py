#Binary tree - a tree with only two children: left and right 

def invert_tree(root):
    if root is None:
        return root
    root.left,root.right=root.right,root.left
    