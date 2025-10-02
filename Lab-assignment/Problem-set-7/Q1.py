class removed:
    pass

class HashTable:
    def __init__(self):
        self.capcaity = 13
        self.table = [None] * self.capacity
        self.size = 0
    
    def H(self, x):
        index = 0
        s = str(x)
        for char in s:
            index += (ord(char) ^ 237461) & 0xFFFFFFFF
        
        return index % self.capacity
    
    def insert(self, item):
        key = item[0]
        index = self.H(key)
        while self.table[index] is not None and self.table[index] is not removed:
            if index == self.H(key) - 1:
                raise "Table full error"
                return
            index = (index + 1) % self.capacity
        self.table[index] = item
    
    def delete(self, key):
        index = self.H(key)
        while self.table[index][0] != key:
            if index == self.H(key) - 1:
                raise "Item not found"
                return
            index = (index + 1) % self.capacity
        if index:
            self.table[index] = removed()
    
    def search(self, key):
        index = self.H(key)
        while self.table[index] is not None:
            if self.table[index] is removed or self.table[index][0] != key:
                index = (index + 1) % self.capacity
            else:
                return self.table[index]
            