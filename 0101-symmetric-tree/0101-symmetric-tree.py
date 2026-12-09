class Solution(object):
    def isSymmetric(self, root):

        def preorder(node):
            if node is None:
                return ["None"]

            return [node.val] + preorder(node.left) + preorder(node.right)

        def mirror(node):
            if node is None:
                return ["None"]

            return [node.val] + mirror(node.right) + mirror(node.left)

        return preorder(root.left) == mirror(root.right)
    

            

       
        