class Node:
    def __init__(self, value = 0):
        """
        Make a new node. For the Linked List classes.
        :param value:
        """
        self.value = value
        self.next = None
        self.prev = None

class SLL:
    def __init__(self):
        """
        Initialize the Singly Linked List (SLL) with a Node class.
        """
        self.head = None
        self.size = 0

    def insert_head(self, value):
        """
        Insert a new node at the head of the SLL
        :param value: Any data type
        :return: None
        """
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
        else:
            new_node.next = self.head
            self.head = new_node
        self.size += 1

    def insert_tail(self, value):
        """
        Insert a new node at the tail the of SLL.
        :param value: Any data type
        :return: None
        """
        new_node = Node(value)
        self.size += 1
        if self.head is None:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        return

    def insert(self, value, look):
        new_node = Node(value)
        current = self.head
        self.size += 1
        while current.next:
            if current.value == look:
                new_node.next = current.next
                current.next = new_node
                return
        current.next = new_node
        return

    def remove_head(self):
        """
        Remove the node at the head of the SLL.
        :return: Removed node
        """
        if self.head is None:
            return None
        removed_node = self.head
        self.head = self.head.next
        self.size -= 1
        return removed_node

    def remove_tail(self):
        """
        Remove the node at the tail of the SLL.
        :return: Removed node
        """
        if not self.head:
            return None
        current = self.head
        while current.next.next:
            current = current.next
        removed_node = current.next
        current.next = None
        self.size -= 1
        return removed_node

    def remove(self, value):
        """
        Remove a node with a given value.
        :param value:
        :return: None
        """
        if self.head is None:
            return None

        if self.head.value == value:
            removed_node = self.head
            self.head = self.head.next
            self.size -= 1
            return removed_node

        current_node = self.head
        while current_node.next is not None:
            if current_node.next.value == value:
                removed_node = current_node.next
                current_node.next = removed_node.next
                self.size -= 1
                return removed_node.value
            current_node = current_node.next
        return None

    def display(self):
        """
        Display all the nodes in the SLL.
        :return: None
        """
        if self.head is None:
            print("Empty list")
            return None
        else:
            current_node = self.head
            print(f"head -> ",end="")
            while current_node is not None:
                print(f"{current_node.value}", end="")
                if current_node.next is not None:
                    print(" -> ", end="")
                current_node = current_node.next
            print(" -> None")
            return None

class DLL:
    def __init__(self):
        """
        Initialize the Doubly Linked List (DLL) with a Node class.
        """
        self.node = Node
        self.head = None
        self.tail = None
        self.size = 0

    def insert(self, value, head=True, tail=False, element=None):
        """
        Default behavior: Add a new node at the head of the DLL.
        Insert a new node at the head or the tail or after an element of the DLL.
        :param value: any data type
        :param head: True if you want to insert at head
        :param tail: True if you want to insert at tail
        :param element: value of the node you are looking for in the list
        :return: None
        """
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
            self.size += 1
            return None

        if element is not None:
            current = self.head
            while current.next is not None and current.value != element:
                current = current.next
            new_node.prev = current
            new_node.next = current.next
            if current.next is not None:
                current.next.prev = new_node
            else:
                self.tail = new_node
            current.next = new_node
        elif head:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        elif tail:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return None

    def remove(self, head=True, tail=False, value=None):
        """
        Default behavior: Remove the node at the head of the DLL.
        Remove the node at the head or the tail or with a specific value from the DLL.
        :param head: True if you want to remove at head
        :param tail: True if you want to remove at tail
        :param value: value of the node you are looking for in the list
        :return: Removed node or None
        """
        if self.head is None:
            return None

        if value is not None:
            current = self.head
            while current is not None and current.value != value:
                current = current.next
            if current is None:
                return None  # Value not found

            # Handle removing the head node
            if current.prev is not None:
                current.prev.next = current.next
            else:
                self.head = current.next
                self.head.prev = None

            # Handle removing the tail node
            if current.next is not None:
                current.next.prev = current.prev
            else:
                self.tail = current.prev
                self.tail.next = None

            self.size -= 1
            return current

        elif head:
            removed = self.head
            if self.head == self.tail:
                self.head = None
                self.tail = None
            else:
                self.head = self.head.next
                self.head.prev = None
            self.size -= 1
            return removed

        elif tail:
            removed = self.tail
            if self.head == self.tail:
                self.head = None
                self.tail = None
            else:
                self.tail = self.tail.prev
                self.tail.next = None
            self.size -= 1
            return removed

        return None

    def display(self):
        """
        Display all the nodes in the DLL.
        :return: None
        """
        if self.head is None:
            print("Empty list")
            return None
        else:
            current = self.head
            print(f"head -> ", end="")
            while current is not None:
                print(f"{current.value}", end="")
                if current.next is not None:
                    print(" <-> ", end="")
                current = current.next
            print(" <- tail")
            return None

# Test cases for SLL
print("=== Testing Singly Linked List (SLL) ===")
my_sll = SLL()

# Test inserting at head and tail
print("\n1. Testing insertions:")
my_sll.insert_head(2)
my_sll.insert_head(1)
my_sll.insert_tail(3)
my_sll.insert_tail(4)
my_sll.display()  # Output: head -> 1 -> 2 -> 3 -> 4 -> tail
print(f"Size: {my_sll.size}")

# Test removing by value
print("\n2. Testing remove by value:")
my_sll.remove(3)
my_sll.display()  # Output: head -> 1 -> 2 -> 4 -> tail
print(f"Size: {my_sll.size}")

# Test removing tail
print("\n3. Testing remove tail:")
my_sll.remove_tail()
my_sll.display()  # Output: head -> 1 -> 2 -> tail
print(f"Size: {my_sll.size}")

# Test removing head
print("\n4. Testing remove head:")
my_sll.remove_head()
my_sll.display()  # Output: head -> 2 -> tail
print(f"Size: {my_sll.size}")

# Test edge case - empty list
print("\n5. Testing empty list:")
empty_sll = SLL()
empty_sll.display()  # Output: Empty list
print(f"Remove from empty: {empty_sll.remove_head()}")  # Output: None

print("\n=== Testing Doubly Linked List (DLL) ===")
my_dll = DLL()

# Test adding at head and tail
print("\n1. Testing additions:")
my_dll.insert(2, head=True)
my_dll.insert(1, head=True)
my_dll.insert(3, tail=True)
my_dll.insert(4, tail=True)
my_dll.display()  # Output: head -> 1 <-> 2 <-> 3 <-> 4 <- tail
print(f"Size: {my_dll.size}")

# Test adding after an element
print("\n2. Testing add after element:")
my_dll.insert(2.5, element=2)
my_dll.display()  # Output: head -> 1 <-> 2 <-> 2.5 <-> 3 <-> 4 <- tail
print(f"Size: {my_dll.size}")

# Test removing by value
print("\n3. Testing remove by value:")
my_dll.remove(value=2.5)
my_dll.display()  # Output: head -> 1 <-> 2 <-> 3 <-> 4 <- tail
print(f"Size: {my_dll.size}")

# Test removing head
print("\n4. Testing remove head:")
my_dll.remove(head=True)
my_dll.display()  # Output: head -> 2 <-> 3 <-> 4 <- tail
print(f"Size: {my_dll.size}")

# Test removing tail
print("\n5. Testing remove tail:")
my_dll.remove(tail=True)
my_dll.display()  # Output: head -> 2 <-> 3 <- tail
print(f"Size: {my_dll.size}")

# Test edge cases - single node operations
print("\n6. Testing single node operations:")
single_dll = DLL()
single_dll.insert(100)
single_dll.display()  # Output: head -> 100 <- tail
print(f"Size: {single_dll.size}")
single_dll.remove(head=True)
single_dll.display()  # Output: Empty list
print(f"Size: {single_dll.size}")

# Test invalid operations
print("\n7. Testing invalid operations:")
empty_dll = DLL()
print(f"Remove from empty DLL: {empty_dll.remove(head=True)}")  # Output: None
print(f"Add after non-existent element: {my_dll.insert(999, element=100)}")  # Output: None
my_dll.display()  # Should remain unchanged

# Test removing head by value
print("\n8. Testing remove head by value:")
test_dll = DLL()
test_dll.insert(10)
test_dll.insert(20)
test_dll.insert(30)
test_dll.display()  # Output: head -> 30 <-> 20 <-> 10 <- tail
test_dll.remove(value=30)  # Remove head
test_dll.display()  # Output: head -> 20 <-> 10 <- tail

# Test removing tail by value
print("\n9. Testing remove tail by value:")
test_dll.remove(value=10)  # Remove tail
test_dll.display()  # Output: head -> 20 <- tail
print(f"Final size: {test_dll.size}")