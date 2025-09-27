#include <iostream>
#include <stdexcept>

template <typename T>
class PQ_Node {
public:
    T data;
    int key;
    PQ_Node* next;
    explicit PQ_Node(const T& val, int key) : data(val), key(key), next(nullptr) {}
};

template <typename T>
class PQ {
    PQ_Node<T>* head;
public:
    PQ() : head(nullptr){}

    ~PQ() {
        clear();
    }

    [[nodiscard]] bool is_empty() const {
        return head == nullptr;
    }

    void enqueue(const T& data, int key) {
        auto* new_node = new PQ_Node<T>(data, key);
        if (!head) {
            head = new_node;
            return;
        }

        if (head->key > key) {
            new_node->next = head;
            head = new_node;
            return;
        }
        auto* temp = head;

        while (temp->next && temp->next->key < key) {
            temp = temp->next;
        }
        new_node->next = temp->next;
        temp->next = new_node;
    }

    T min() {
        if (!head) {
            throw std::underflow_error("Priority queue is empty");
        }
        return head->data;
    }

    T remove_min() {
        if (!head) {
            throw std::underflow_error("Priority queue is empty");
        }
        auto* node = head;
        T removed = node->data;
        head = node->next;
        delete node;
        return removed;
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
    }
};