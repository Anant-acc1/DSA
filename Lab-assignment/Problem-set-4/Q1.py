class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def preorder(root):
    if not root:
        return []
    result = [root.data]
    result.extend(preorder(root.left))
    result.extend(preorder(root.right))
    return result

def postorder(root):
    if not root:
        return []
    result = []
    result.extend(postorder(root.left))
    result.extend(postorder(root.right))
    result.append(root.data)
    return result

def inorder(root):
    if not root:
        return []
    result = []
    result.extend(inorder(root.left))
    result.append(root.data)
    result.extend(inorder(root.right))
    return result

def buildTree(preorder, inorder):
    if not preorder or not inorder:
        return None
    root = Node(preorder[0])
    for i in range(len(inorder)):
        if inorder[i] == preorder[0]:
            break
    root.left = buildTree(preorder[1:(i + 1)], inorder[:i])
    root.right = buildTree(preorder[i + 1:], inorder[i + 1:])
    return root

def test():
    preorder_seq = [1, 2, 4, 5, 3]
    inorder_seq = [4, 2, 5, 1, 3]
    root = buildTree(preorder_seq, inorder_seq)

    print(preorder(root))
    print(inorder(root))
    print(postorder(root))

test()