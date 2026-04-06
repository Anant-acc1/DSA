#pragma once

#include <cstddef>
#include <stdexcept>

template<typename T>
class PQ_Node {
public:
    T data;
    int key;
    PQ_Node* next;

    explicit PQ_Node(const T& val, int key) : data(val), key(key), next(nullptr) {}
};

template<typename T>
class PQ {
    PQ_Node<T>* head;

public:
    PQ() noexcept : head(nullptr) {}

    ~PQ() {
        clear();
    }

    PQ(const PQ&) = delete;
    PQ& operator=(const PQ&) = delete;

    [[nodiscard]] bool is_empty() const noexcept {
        return head == nullptr;
    }

    void enqueue(const T& data, int key) {
        auto* new_node = new PQ_Node<T>(data, key);
        if (!head || key < head->key) {
            new_node->next = head;
            head = new_node;
            return;
        }

        auto* temp = head;
        while (temp->next && temp->next->key <= key) {
            temp = temp->next;
        }
        new_node->next = temp->next;
        temp->next = new_node;
    }

    const T& min() const {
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
    }
};

