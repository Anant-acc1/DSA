class Node:
    def __init__(self, data = 0):
        self.val = data
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, data):
        if self.root is None:
            self.root = Node(data)
            return
        cur = self.root
        prev = None
        while cur is not None:
            prev = cur
            if cur.val > data:
                cur = cur.left
            else:
                cur = cur.right
        if prev.val > data:
            prev.left = Node(data)
        else:
            prev.right = Node(data)
        return

    def search(self, data):
        cur = self.root
        while cur is not None:
            if cur.val == data:
                return cur
            if cur.val > data:
                cur = cur.left
            else:
                cur = cur.right
        return None

    def delete(self, data):
        parent = None
        cur = self.root
        while cur is not None:
            if cur.val == data:
                break
            parent = cur
            if cur.val > data:
                cur = cur.left
            else:
                cur = cur.right
        if cur is None:
            return
        # The node is a leaf
        if not cur.left and not cur.right:
            if parent is None:
                self.root = None
                return
            if parent.left is cur:
                parent.left = None
            else:
                parent.right = None
            return
        # The node is an internal node with only a right child
        if cur.left is None:
            if parent is None:
                self.root = cur.right
                return
            if parent.left is cur:
                parent.left = cur.right
            else:
                parent.right = cur.right
            return
        # The node is an internal node with only a left child
        if cur.right is None:
            if parent is None:
                self.root = cur.left
                return
            if parent.left is cur:
                parent.left = cur.left
            else:
                parent.right = cur.left
            return
        # The node has left and right child
        inorder_next = cur.right
        inorder_next_parent = cur
        while inorder_next.left is not None:
            inorder_next_parent = inorder_next
            inorder_next = inorder_next.left
        cur.val = inorder_next.val
        if inorder_next_parent == cur:
            cur.right = inorder_next.right
        else:
            inorder_next_parent.left = inorder_next.right

    def preorder(self, root):
        if root is None:
            return []
        return [root.val] + self.preorder(root.left) + self.preorder(root.right)

    def inorder(self, root):
        if root is None:
            return []
        return self.inorder(root.left) + [root.val] + self.inorder(root.right)

    def postorder(self, root):
        if root is None:
            return []
        return self.postorder(root.left) + self.postorder(root.right) + [root.val]

    def maketree(self, preorder, inorder):
        if not preorder or not inorder:
            return None
        root = Node(preorder[0])
        index = inorder.index(root.val)
        left_inorder = inorder[:index]
        right_inorder = inorder[index + 1:]
        left_preorder = preorder[1:index + 1]
        right_preorder = preorder[index + 1:]
        root.left = self.maketree(left_preorder, left_inorder)
        root.right = self.maketree(right_preorder, right_inorder)
        return root

tree = BST()

print("--- Test Case 1: Empty Tree ---")
print("Preorder Traversal (empty):", tree.preorder(tree.root))
print("Inorder Traversal (empty):", tree.inorder(tree.root))
print("Postorder Traversal (empty):", tree.postorder(tree.root))
print("Search in empty tree (10):", tree.search(10))
print("-" * 20)

vals = [10, 5, 15, 2, 7, 12, 18, 1, 6, 8]
for i in vals:
    tree.insert(i)

print("--- Test Case 2: Tree with multiple nodes ---")
print("Preorder Traversal:")
print(tree.preorder(tree.root))
print("Inorder Traversal:")
print(tree.inorder(tree.root))
print("Postorder Traversal:")
print(tree.postorder(tree.root))

search_value_exist = 7
found_node_exist = tree.search(search_value_exist)
if found_node_exist:
    print(f"Node with value {search_value_exist} found.")
else:
    print(f"Node with value {search_value_exist} not found.")

search_value_not_exist = 99
found_node_not_exist = tree.search(search_value_not_exist)
if found_node_not_exist:
    print(f"Node with value {search_value_not_exist} found.")
else:
    print(f"Node with value {search_value_not_exist} not found.")

print("Search for root (10):", tree.search(10) is not None)
print("Search for a leaf (1):", tree.search(1) is not None)
print("Search for a non-existent value (100):", tree.search(100) is not None)

print("-" * 20)

print("--- Test Case 3: Single Node Tree ---")
single_node_tree = BST()
single_node_tree.insert(50)
print("Preorder Traversal (single node):", single_node_tree.preorder(single_node_tree.root))
print("Inorder Traversal (single node):", single_node_tree.inorder(single_node_tree.root))
print("Postorder Traversal (single node):", single_node_tree.postorder(single_node_tree.root))
print("Search in single node tree (50):", single_node_tree.search(50) is not None)
print("Search in single node tree (100):", single_node_tree.search(100) is not None)
print("-" * 20)

print("--- Test Case 4: Delete Function ---")
tree_for_deletion = BST()

vals = [10, 5, 15, 2, 7, 12, 18]
for i in vals:
    tree_for_deletion.insert(i)

print("Original Inorder Traversal:", tree_for_deletion.inorder(tree_for_deletion.root))
tree_for_deletion.delete(2)  # delete leaf
print("After deleting 2 (leaf):", tree_for_deletion.inorder(tree_for_deletion.root))
tree_for_deletion.delete(7)  # delete node with one child
print("After deleting 7 (one child):", tree_for_deletion.inorder(tree_for_deletion.root))
tree_for_deletion.delete(15)  # delete node with two children
print("After deleting 15 (two children):", tree_for_deletion.inorder(tree_for_deletion.root))
tree_for_deletion.delete(10)  # delete root
print("After deleting 10 (root):", tree_for_deletion.inorder(tree_for_deletion.root))
tree_for_deletion.delete(99)  # delete non-existent
print("After deleting 99 (non-existent):", tree_for_deletion.inorder(tree_for_deletion.root))
# Delete all remaining nodes
for v in [5, 12, 18]:
    tree_for_deletion.delete(v)
print("After deleting all nodes:", tree_for_deletion.inorder(tree_for_deletion.root))
print("-" * 20)