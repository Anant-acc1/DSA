class ST_Node:
    def __init__(self, data = 0):
        self.val = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = ST_Node(data)
        new_node.next = self.top
        self.top = new_node
        return

    def pop(self):
        if not self.top:
            return None
        deleted = self.top.val
        self.top = self.top.next
        return deleted

    def peek(self):
        if not self.top:
            return None
        return self.top.val

    def is_empty(self):
        return self.top is None