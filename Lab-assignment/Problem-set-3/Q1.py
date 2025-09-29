class Node:
    def __init__(self, data):
        self.val = data
        self.next = None

class Stack:
    def __init__(self):
        self.top = None

    def clear(self):
        self.top = None

    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        return

    def pop(self):
        if not self.top:
            return None
        deleted = self.top.val
        self.top = self.top.next
        return deleted

    def is_empty(self):
        return self.top is None

class Notepad:
    def __init__(self):
        self.text = ""
        self.undo_stack = Stack()
        self.redo_stack = Stack()

    def write(self, new_text):
        self.undo_stack.push(self.text)
        self.redo_stack.clear()
        self.text += new_text

    def undo(self):
        if self.undo_stack.is_empty():
            return
        self.redo_stack.push(self.text)
        self.text = self.undo_stack.pop()

    def redo(self):
        if self.redo_stack.is_empty():
            return
        self.undo_stack.push(self.text)
        self.text = self.redo_stack.pop()

    def show(self):
        print(self.text)
        return

def menu():
    pad = Notepad()
    while True:
        print("1. Write")
        print("2. Undo")
        print("3. Redo")
        print("4. Show")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            pad.write(input("Enter text: "))
        elif choice == 2:
            pad.undo()
        elif choice == 3:
            pad.redo()
        elif choice == 4:
            pad.show()
        elif choice == 5:
            break
        else:
            print("Invalid choice.")

def test():
    pad = Notepad()
    pad.write("Hello")
    pad.write(" World")
    pad.undo()
    pad.show()
    pad.redo()
    pad.show()

test()