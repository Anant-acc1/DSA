class MinHeap:
    def __init__(self):
        self.heap = []

    def up_heap(self, index):
        parent = (index - 1) // 2
        if parent >= 0 and self.heap[parent] > self.heap[index]:
            self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
            self.up_heap(parent)

    def down_heap(self, index):
        lc = index * 2 + 1
        rc = index * 2 + 2
        min_index = index
        if lc < len(self.heap) and self.heap[lc] < self.heap[min_index]:
            min_index = lc
        if rc < len(self.heap) and self.heap[rc] < self.heap[min_index]:
            min_index = rc
        if min_index != index:
            self.heap[index], self.heap[min_index] = self.heap[min_index], self.heap[index]
            self.down_heap(min_index)

    def insert(self, key):
        self.heap.append(key)
        self.up_heap(len(self.heap) - 1)
        return

    def removeMin(self):
        if len(self.heap) == 0:
            return None
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        min_val = self.heap.pop()
        self.down_heap(0)
        return min_val

    def heapify(self, array):
        n = len(array)
        index = (n - 1) // 2
        for i in range(index, -1, -1):
            self.down_heap(i)

    def show(self):
        print(self.heap)

class MaxHeap:
    def __init__(self):
        self.heap = []

    def upheap(self, index):
        parent = (index - 1) // 2
        if parent >= 0 and self.heap[parent] < self.heap[index]:
            self.heap[parent], self.heap[index] = self.heap[index], self.heap[parent]
            self.upheap(parent)

    def downheap(self, index):
        lc = index * 2 + 1
        rc = index * 2 + 2
        min_index = index
        if lc < len(self.heap) and self.heap[lc] > self.heap[min_index]:
            min_index = lc
        if rc < len(self.heap) and self.heap[rc] > self.heap[min_index]:
            min_index = rc
        if min_index != index:
            self.heap[index], self.heap[min_index] = self.heap[min_index], self.heap[index]
            self.downheap(min_index)

    def insert(self, key):
        self.heap.append(key)
        self.upheap(len(self.heap) - 1)
        return

    def removeMax(self):
        if len(self.heap) == 0:
            return None
        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
        max_val = self.heap.pop()
        self.downheap(0)
        return max_val

    def heapify(self, array):
        n = len(array)
        index = (n - 1) // 2
        for i in range(index, -1, -1):
            self.downheap(i)

    def show(self):
        print(self.heap)

def test():
    mh = MinHeap()
    mh.insert(5)
    mh.insert(3)
    mh.insert(8)
    mh.show()
    print(mh.removeMin())
    print(mh.removeMin())
    print(mh.removeMin())
    print(mh.removeMin())
    mh.show()

    mx = MaxHeap()
    mx.insert(5)
    mx.insert(3)
    mx.insert(8)
    mx.show()
    print(mx.removeMax())
    print(mx.removeMax())
    print(mx.removeMax())
    print(mx.removeMax())
    mx.show()

test()