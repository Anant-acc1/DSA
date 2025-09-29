class CircularQueue:

    def __init__(self):
        self.SIZE = 5
        self.front = -1
        self.rear = -1
        self.queue = [None] * self.SIZE

    def is_Full(self):
        return (self.rear + 1) % self.SIZE == self.front

    def is_Empty(self):
        return self.front == -1

    def enQueue(self, element):
        if self.is_Full():
            print("Queue is full")
            return

        if self.is_Empty():
            self.front = 0

        self.rear = (self.rear + 1) % self.SIZE
        self.queue[self.rear] = element
        print(f"Inserted {element}")
        return

    def deQueue(self):
        if self.is_Empty():
            print("Queue is empty")
            return -1
        removed = self.queue[self.front]
        self.queue[self.front] = None
        self.front = (self.front + 1) % self.SIZE

        if self.front == self.rear:
            self.front = self.rear = -1

        return removed

    def display(self):
        if self.is_Empty():
            print("Empty Queue")
            return
        print(f"Front: {self.front}, Rear: {self.rear}")
        cur = self.front
        while cur != self.rear:
            print(self.queue[cur])
            cur = (cur + 1) % self.SIZE
        print(self.queue[cur])
        return

def test():
    myQ = CircularQueue()

    myQ.deQueue()

    myQ.enQueue(1)
    myQ.enQueue(2)
    myQ.enQueue(3)
    myQ.enQueue(4)
    myQ.enQueue(5)
    myQ.enQueue(6)

    myQ.display()

    x = myQ.deQueue()
    x = myQ.deQueue()

    myQ.display()

test()