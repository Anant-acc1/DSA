class ST_Node:
    def __init__(self, data = 0):
        self.val = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def push(self, data):
        new_node = ST_Node(data)
        if not self.top:
            self.top = new_node
            return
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

def is_balanced(string):
    st = Stack()

    open = "({["
    close = ")}]"

    for i in string:
        if i in open:
            st.push(i)
        elif i in close:
            if st.is_empty():
                return False
            if close.index(i) != open.index(st.pop()):
                return False
    return st.is_empty()

def test():
    expressions = ["(a + b)", "[a * (b + c)]", "{[()]}", "([)]", "((())"]
    for expression in expressions:
        print(f"{expression}: {is_balanced(expression)}")

test()