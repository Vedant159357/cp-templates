class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, val):
        if not root:
            return TreeNode(val)

        if val < root.val:
            root.left = self.insert(root.left, val)
        elif val > root.val:
            root.right = self.insert(root.right, val)

        return root

    def search(self, root, val):
        if not root or root.val == val:
            return root

        if val < root.val:
            return self.search(root.left, val)

        return self.search(root.right, val)

    def minimum(self, root):
        while root.left:
            root = root.left
        return root

    def delete(self, root, val):
        if not root:
            return None

        if val < root.val:
            root.left = self.delete(root.left, val)

        elif val > root.val:
            root.right = self.delete(root.right, val)

        else:
            if not root.left:
                return root.right

            if not root.right:
                return root.left

            successor = self.minimum(root.right)
            root.val = successor.val
            root.right = self.delete(root.right, successor.val)

        return root
