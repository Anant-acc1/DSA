#include <iostream>
#include <stdexcept>


template<typename T>
class Qu_Node {
public:
    T data;
    Qu_Node* next;
    explicit Qu_Node(const T& val) : data(val), next(nullptr) {}
};

template<typename T>
class Queue {
    Qu_Node<T>* head;
    Qu_Node<T>* tail;
public:
    Queue() : head(nullptr), tail(nullptr) {}

    ~Queue() {
        clear();
    }

    [[nodiscard]] bool is_empty() const {
        return head == nullptr;
    }

    void enqueue(const T& data) {
        auto* new_node = new Qu_Node<T>(data);
        if (!head) {
            head = tail = new_node;
            return;
        }
        tail->next = new_node;
        tail = new_node;
    }

    T dequeue() {
        if (!head) {
            throw std::underflow_error("Dequeue from empty queue");
        }
        auto* node = head;
        T removed = node->data;
        head = node->next;
        if (!head) {
            tail = nullptr;
        }
        delete node;
        return removed;
    }

    const T& front() const {
        if (!head) {
            throw std::underflow_error("Dequeue from empty queue");
        }
        return head->data;
    }

    [[nodiscard]] int len() const {
        int len = 0;
        auto* temp = head;
        while (temp) {
            len++;
            temp = temp->next;
        }
        return len;
    }

    void clear() {
        while (head) {
            auto* node = head;
            head = head->next;
            delete node;
        }
        tail = nullptr;
    }
};
