class Solution:
    def inorderSuccessor(self, root: TreeNode, p: TreeNode) -> Optional[TreeNode]:

        successor = None
            
        while root != None:

            if root.val > p.val:
                successor = root
                root = root.left
            else:
                root = root.right

        return successor
