#include <iostream>
#include <stdexcept>


template<typename T>
class St_Node {
public:
    T data;
    St_Node* next;
    explicit St_Node(const T& val) : data(val), next(nullptr) {}
};

template<typename T>
class Stack {
    St_Node<T>* head;
public:
    Stack() : head(nullptr) {}

    ~Stack() {
        clear();
    }

    [[nodiscard]] bool is_empty() const {
        return head == nullptr;
    }

    void push(const T& data) {
        auto* new_node = new St_Node<T>(data);
        new_node->next = head;
        head = new_node;
    }

    T pop() {
        if (!head) {
            throw std::underflow_error("Pop from empty stack");
        }
        auto* node = head;
        T removed = node->data;
        head = node->next;
        delete node;
        return removed;
    }

    const T& top() const {
        if (!head) {
            throw std::underflow_error("Top from empty stack");
        }
        return head->data;
    }

    void clear() {
        while (head) {
            auto* node = head;
            head = head->next;
            delete node;
        }
    }

    int len() {
        int len = 0;
        auto* temp = head;
        while (temp) {
            len++;
            temp = temp->next;
        }
        return len;
    }
};
