#pragma once

#include <cstddef>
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
    Queue() noexcept : head(nullptr), tail(nullptr) {}

    ~Queue() {
        clear();
    }

    Queue(const Queue&) = delete;
    Queue& operator=(const Queue&) = delete;

    [[nodiscard]] bool is_empty() const noexcept {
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
            throw std::underflow_error("Front from empty queue");
        }
        return head->data;
    }

    [[nodiscard]] std::size_t len() const noexcept {
        std::size_t length = 0;
        for (auto* temp = head; temp; temp = temp->next) {
            ++length;
        }
        return length;
    }

    void clear() noexcept {
        while (head) {
            auto* node = head;
            head = head->next;
            delete node;
        }
        tail = nullptr;
    }
};

