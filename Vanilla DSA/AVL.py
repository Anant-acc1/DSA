class Node:
    def __init__(self, data):
        self.val = data
        self.left = None
        self.right = None
        self.parent = None


class AVL:
    def __init__(self):
        self.root = None

    def get_height(self, node):
        if not node:
            return 0
        return max(self.get_height(node.left), self.get_height(node.right)) + 1

    def get_balance(self, node):
        if not node:
            return 0
        return self.get_height(node.left) - self.get_height(node.right)

    def left_rotation(self, node):
        new_root = node.right
        node.right = new_root.left
        if new_root.left:
            new_root.left.parent = node
        new_root.parent = node.parent
        if not node.parent:
            self.root = new_root
        elif node == node.parent.left:
            node.parent.left = new_root
        else:
            node.parent.right = new_root
        new_root.left = node
        node.parent = new_root
        return new_root

    def right_rotation(self, node):
        new_root = node.left
        node.left = new_root.right
        if new_root.right:
            new_root.right.parent = node
        new_root.parent = node.parent
        if not node.parent:
            self.root = new_root
        elif node == node.parent.left:
            node.parent.left = new_root
        else:
            node.parent.right = new_root
        new_root.right = node
        node.parent = new_root
        return new_root

    def search(self, data):
        cur = self.root
        while cur:
            if cur.val == data:
                return cur
            cur = cur.left if data < cur.val else cur.right
        return None

    def rebalance(self, node):
        while node:
            balance = self.get_balance(node)
            if balance > 1:
                if self.get_balance(node.left) < 0:
                    self.left_rotation(node.left)
                node = self.right_rotation(node)
            elif balance < -1:
                if self.get_balance(node.right) > 0:
                    self.right_rotation(node.right)
                node = self.left_rotation(node)
            node = node.parent

    def insert(self, data):
        if not self.root:
            self.root = Node(data)
            return

        cur = self.root
        while cur:
            if data < cur.val:
                if not cur.left:
                    cur.left = Node(data)
                    cur.left.parent = cur
                    break
                cur = cur.left
            else:
                if not cur.right:
                    cur.right = Node(data)
                    cur.right.parent = cur
                    break
                cur = cur.right

        self.rebalance(cur)

    '''def delete(self, data):
        node = self.search(data)
        if not node:
            return

        def transplant(u, v):
            if not u.parent:
                self.root = v
            elif u == u.parent.left:
                u.parent.left = v
            else:
                u.parent.right = v
            if v:
                v.parent = u.parent

        if not node.left:
            transplant(node, node.right)
            self.rebalance(node.parent)
        elif not node.right:
            transplant(node, node.left)
            self.rebalance(node.parent)
        else:
            succ = node.right
            while succ.left:
                succ = succ.left
            if succ.parent != node:
                transplant(succ, succ.right)
                succ.right = node.right
                succ.right.parent = succ
            transplant(node, succ)
            succ.left = node.left
            succ.left.parent = succ
            self.rebalance(succ.parent)'''
    #A type of delete function that was simplified by claude. Needs to be analyzed some more

    def delete(self, data):
        node = self.search(data)
        if not node:
            return

        if not node.left and not node.right:
            if not node.parent:
                self.root = None
                return
            if node == node.parent.left:
                node.parent.left = None
            else:
                node.parent.right = None
            self.rebalance(node.parent)

        elif not node.left and node.right:
            if not node.parent:
                self.root = node.right
                node.right.parent = None
                return
            if node == node.parent.left:
                node.parent.left = node.right
                node.right.parent = node.parent
            else:
                node.parent.right = node.right
                node.right.parent = node.parent
            self.rebalance(node.parent)

        elif node.left and not node.right:
            if not node.parent:
                self.root = node.left
                node.left.parent = None
                return
            if node == node.parent.left:
                node.parent.left = node.left
                node.left.parent = node.parent
            else:
                node.parent.right = node.left
                node.left.parent = node.parent
            self.rebalance(node.parent)

        else:
            successor = node.right
            while successor.left:
                successor = successor.left
            node.val = successor.val
            if successor.parent == node:
                node.right = successor.right
                if successor.right:
                    successor.right.parent = node
            else:
                successor.parent.left = successor.right
                if successor.right:
                    successor.right.parent = successor.parent
            self.rebalance(successor.parent)

    def preorder(self, node):
        if not node:
            return []
        return [node.val] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if not node:
            return []
        return self.inorder(node.left) + [node.val] + self.inorder(node.right)

    def postorder(self, node):
        if not node:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.val]

# Create an AVL tree
avl_tree = AVL()

# Insert some values
values_to_insert = [10, 20, 30, 40, 50, 25]
for val in values_to_insert:
    avl_tree.insert(val)
    print(f"Inserted {val}. Inorder traversal: {avl_tree.inorder(avl_tree.root)}")
    print("-" * 20)

# Test search
search_value = 30
found_node = avl_tree.search(search_value)
print(f"Found node with value {search_value}" if found_node else f"Node with value {search_value} not found")

search_value = 100
found_node = avl_tree.search(search_value)
print(f"Found node with value {search_value}" if found_node else f"Node with value {search_value} not found")

# Test insertion of another value
print("\nInserting 5:")
avl_tree.insert(5)
print(avl_tree.inorder(avl_tree.root))
print("-" * 20)

# Test deletion
print("\nDeleting 20:")
avl_tree.delete(20)
print(avl_tree.inorder(avl_tree.root))
print("-" * 20)

print("\nDeleting 10:")
avl_tree.delete(10)
print(avl_tree.inorder(avl_tree.root))
print("-" * 20)

print("\nDeleting 50:")
avl_tree.delete(50)
print(avl_tree.inorder(avl_tree.root))
print("-" * 20)