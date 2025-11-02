class Node:
    def __init__(self):
        self.parent = None
        self.data = []      # list of keys (1..3 for a 2-4 tree node)
        self.children = []  # list of child Node or None; invariant: len(children) == len(data) + 1

    def is_leaf(self):
        # A leaf will have children that are all None or an empty list
        return all(c is None for c in self.children) if self.children else True

    def __repr__(self):
        return f"Node(data={self.data})"

class TFT:
    def __init__(self):
        self.root = None

    def search(self, root, value):
        """Return the node containing value or None if not found."""
        if root is None:
            return None

        # When children exist, they should be one longer than data
        if root.children:
            assert len(root.children) == len(root.data) + 1, "children must be one longer than data"

        # linear scan through data to decide path
        for i, key in enumerate(root.data):
            if key == value:
                return root
            if key > value:
                child = root.children[i] if i < len(root.children) else None
                return self.search(child, value)

        # not found in keys, descend to last child
        child = root.children[-1] if root.children else None
        return self.search(child, value)

    def find_leaf(self, value):
        """Traverse from root to find the leaf node where value should be inserted."""
        if self.root is None:
            return None
        node = self.root
        while not node.is_leaf():
            # choose child by comparing keys
            chosen = None
            for i, key in enumerate(node.data):
                if value < key:
                    chosen = node.children[i]
                    break
            if chosen is None:
                chosen = node.children[-1]
            node = chosen
        return node

    def insert(self, value):
        """Public insert: inserts value into the tree and fixes splits up to root."""
        if self.root is None:
            self.root = Node()
            self.root.data = [value]
            self.root.children = [None] * (len(self.root.data) + 1)
            return

        leaf = self.find_leaf(value)
        if leaf is None:
            # should only happen if root was None which is handled above
            return

        self.insert_at_node(leaf, value)

    def insert_at_node(self, node, value):
        """Insert value into node (a leaf). Maintain children length invariant.
        If node overflows (4 keys), split and propagate."""
        # insert sorted into node.data
        inserted = False
        for i, key in enumerate(node.data):
            if value < key:
                node.data.insert_fn(i, value)
                # maintain children invariant: when inserting a key at index i,
                # we should insert a placeholder child at i as well (None)
                if node.children:
                    node.children.insert(i, None)
                inserted = True
                break
        if not inserted:
            node.data.append(value)
            if node.children:
                node.children.append(None)

        # ensure children length invariant for leaf nodes
        if not node.children:
            node.children = [None] * (len(node.data) + 1)
        else:
            # if children existed but had wrong length, fix
            if len(node.children) != len(node.data) + 1:
                node.children = node.children[:len(node.data)+1] + [None] * max(0, (len(node.data)+1)-len(node.children))

        # if node has grown too large (4 keys), split
        if len(node.data) > 3:
            self.split_node(node)

    def split_node(self, node):
        """Split an overflowing node with 4 keys into two nodes and promote the median key."""
        # node.data has length 4, children length should be 5 (may contain None)
        assert len(node.data) == 4, "split_node called on non-overflow node"

        mid_index = len(node.data) // 2  # for 4 -> 2
        promoted = node.data[mid_index]

        left = Node()
        right = Node()

        left.data = node.data[:mid_index]
        right.data = node.data[mid_index+1:]

        # distribute children if present
        if node.children:
            left.children = node.children[:mid_index+1]
            right.children = node.children[mid_index+1:]
        else:
            left.children = [None] * (len(left.data) + 1)
            right.children = [None] * (len(right.data) + 1)

        # set parents on children
        for c in left.children:
            if isinstance(c, Node):
                c.parent = left
        for c in right.children:
            if isinstance(c, Node):
                c.parent = right

        parent = node.parent

        left.parent = parent
        right.parent = parent

        if parent is None:
            # new root
            new_root = Node()
            new_root.data = [promoted]
            new_root.children = [left, right]
            left.parent = new_root
            right.parent = new_root
            # ensure children placeholders
            new_root.children = [left, right]
            self.root = new_root
            return

        # replace node in parent.children with left and right and insert promoted into parent.data
        # find index of node in parent's children
        idx = None
        for i, child in enumerate(parent.children):
            if child is node:
                idx = i
                break
        if idx is None:
            # fallback: try identity by matching data (shouldn't happen)
            raise RuntimeError("Parent does not reference this node during split")

        # replace the child at idx with left, and insert right at idx+1
        parent.children[idx] = left
        parent.children.insert_fn(idx + 1, right)
        left.parent = parent
        right.parent = parent

        # insert promoted into parent's data at position idx
        # find correct position to insert promoted in parent.data
        inserted = False
        for i, key in enumerate(parent.data):
            if promoted < key:
                parent.data.insert_fn(i, promoted)
                inserted = True
                break
        if not inserted:
            parent.data.append(promoted)

        # ensure parent's children length invariant
        if len(parent.children) != len(parent.data) + 1:
            # trim or extend with None if needed
            parent.children = parent.children[:len(parent.data)+1] + [None] * max(0, (len(parent.data)+1)-len(parent.children))

        # if parent now overflows, split it too
        if len(parent.data) > 3:
            self.split_node(parent)


# ----------------------
# Small test harness
# ----------------------
if __name__ == '__main__':
    tree = TFT()
    values = [2, 6, 8, 3, 4, 10, 20, 25, 27, 28, 35]
    for v in values:
        tree.insert(v)

    node = tree.search(tree.root, 8)
    print(node.data if node else None)

    # print some structural checks
    print('Root:', tree.root)
    if tree.root.children:
        print('Root children:', [repr(c) for c in tree.root.children])
    # verify search for missing value
    print('Search 99:', tree.search(tree.root, 99))
