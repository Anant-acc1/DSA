class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class Queue:
    def __init__(self):
        self.front = None
        self.rear = None

    def enqueue(self, data):
        new_node = Node(data)
        if not self.front:
            self.front = new_node
            self.rear = new_node
            return
        self.rear.next = new_node
        self.rear = new_node
        return

    def dequeue(self):
        if not self.front:
            return None
        deleted = self.front.data
        self.front = self.front.next
        return deleted

    def peek(self):
        if not self.front:
            return None
        return self.front.data

    def is_empty(self):
        return self.front is None

    def __len__(self):
        current = self.front
        count = 0
        while current:
            count += 1
            current = current.next
        return count

    def display(self):
        current = self.front
        while current:
            print(current.data, end=" ")
            current = current.next
        print()

q = Queue()
q.enqueue(1)
q.enqueue(2)
q.enqueue(3)
q.enqueue(4)
q.enqueue(5)
q.display()
print(q.peek())
print(len(q))
print(q.dequeue())
q.display()