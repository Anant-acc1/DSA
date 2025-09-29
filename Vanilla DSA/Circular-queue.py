class CircularQueue():
  def __init__(self, size=5):
    self.size = size
    self.front = -1
    self.rear = -1
    self.queue = [None] * self.size

  def is_Full(self):
    return (self.rear + 1) % self.size == self.front

  def is_Empty(self):
    return self.front == -1

  def enQueue(self, element):
    if self.is_Full():
      print("Queue is full")
      return
    else:
      if self.is_Empty():
        self.front = 0
        self.rear = 0
        self.queue[self.rear] = element
      else:
        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = element

  def deQuene(self):
    if self.is_Empty():
      print("Queue is empty")
      return -1
    removed = self.queue[self.front]
    self.queue[self.front] = None
    self.front = (self.front + 1) % self.size
    if self.front == self.rear:
      self.front = -1
      self.rear = -1
    return removed

  def Display(self):
    if self.is_Empty():
      print("Empty Queue")
      return
    cur = self.front
    print(f"front: {self.front}\nrear: {self.rear}\nElements:")
    while cur != self.rear:
      print(self.queue[cur])
      cur = (cur + 1) % self.size
    print(self.queue[cur])