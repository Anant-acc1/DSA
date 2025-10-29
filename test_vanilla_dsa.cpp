#include <iostream>
#include "Vanilla DSA/Stack.cpp"
#include "Vanilla DSA/Queue.cpp"
#include "Vanilla DSA/Priority_Queue.cpp"
#include "Vanilla DSA/Linked_List.cpp"
#include "Vanilla DSA/Binary_Tree.cpp"

int main() {
    // Stack test
    std::cout << "=== Stack Test ===" << std::endl;
    Stack<int> s;
    s.push(10);
    s.push(20);
    s.push(30);
    std::cout << "Stack top: " << s.top() << std::endl;
    std::cout << "Stack pop: " << s.pop() << std::endl;
    std::cout << "Stack len: " << s.len() << std::endl;
    std::cout << "Stack is_empty: " << s.is_empty() << std::endl;
    s.clear();
    std::cout << "Stack cleared, is_empty: " << s.is_empty() << std::endl;

    // Queue test
    std::cout << "\n=== Queue Test ===" << std::endl;
    Queue<int> q;
    q.enqueue(1);
    q.enqueue(2);
    q.enqueue(3);
    std::cout << "Queue front: " << q.front() << std::endl;
    std::cout << "Queue dequeue: " << q.dequeue() << std::endl;
    std::cout << "Queue len: " << q.len() << std::endl;
    std::cout << "Queue is_empty: " << q.is_empty() << std::endl;
    q.clear();
    std::cout << "Queue cleared, is_empty: " << q.is_empty() << std::endl;

    // Priority Queue test
    std::cout << "\n=== Priority Queue Test ===" << std::endl;
    PQ<std::string> pq;
    pq.enqueue("low", 5);
    pq.enqueue("medium", 3);
    pq.enqueue("high", 1);
    std::cout << "PQ min: " << pq.min() << std::endl;
    std::cout << "PQ remove_min: " << pq.remove_min() << std::endl;
    std::cout << "PQ len: " << pq.len() << std::endl;
    std::cout << "PQ is_empty: " << pq.is_empty() << std::endl;
    pq.clear();
    std::cout << "PQ cleared, is_empty: " << pq.is_empty() << std::endl;

    // Singly Linked List test
    std::cout << "\n=== Singly Linked List Test ===" << std::endl;
    SLL<int> sll;
    sll.insert_head(1);
    sll.insert_tail(2);
    sll.insert_tail(3);
    sll.display();
    std::cout << "SLL find 2: " << sll.find(2) << std::endl;
    std::cout << "SLL remove 2: " << sll.remove(2) << std::endl;
    sll.display();
    sll.clear();
    sll.display();

    // Doubly Linked List test
    std::cout << "\n=== Doubly Linked List Test ===" << std::endl;
    DLL<int> dll;
    dll.insert_head(1);
    dll.insert_tail(2);
    dll.insert_tail(3);
    dll.display();
    std::cout << "DLL find 3: " << dll.find(3) << std::endl;
    std::cout << "DLL remove 3: " << dll.remove(3) << std::endl;
    dll.display();
    dll.clear();
    dll.display();

    // Binary Tree test
    std::cout << "\n=== Binary Tree Test ===" << std::endl;
    BT<int> bt;
    bt.insert(5);
    bt.insert(3);
    bt.insert(7);
    bt.insert(2);
    bt.insert(4);
    std::cout << "BT inorder: ";
    auto inorder = bt.inorder(bt.get_root());
    for (auto v : inorder) std::cout << v << " ";
    std::cout << std::endl;
    std::cout << "BT remove 3" << std::endl;
    bt.remove(3);
    std::cout << "BT inorder after remove: ";
    inorder = bt.inorder(bt.get_root());
    for (auto v : inorder) std::cout << v << " ";
    std::cout << std::endl;
    bt.clear();
    std::cout << "BT cleared, is_empty: " << bt.is_empty() << std::endl;

    return 0;
}

