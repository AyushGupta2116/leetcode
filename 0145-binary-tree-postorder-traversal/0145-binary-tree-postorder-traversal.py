class Solution(object):
    def postorderTraversal(self, root):
        if not root:
            return []
        else:
            return self.postorderTraversal(root.left)+self.postorderTraversal(root.right)+[root.val]
        
        