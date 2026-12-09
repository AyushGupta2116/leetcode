class Solution(object):
    def isSameTree(self, p, q):

        def preorder(root):
            if root is None:
                return ["None"]

            return [root.val] + preorder(root.left) + preorder(root.right)

        a = preorder(p)
        b = preorder(q)

        if a == b:
            return True
        else:
            return False




                