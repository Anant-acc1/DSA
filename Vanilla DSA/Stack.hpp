#pragma once

#include <cstddef>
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
    Stack() noexcept : head(nullptr) {}

    ~Stack() {
        clear();
    }

    Stack(const Stack&) = delete;
    Stack& operator=(const Stack&) = delete;

    [[nodiscard]] bool is_empty() const noexcept {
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

    void clear() noexcept {
        while (head) {
            auto* node = head;
            head = head->next;
            delete node;
        }
    }

    [[nodiscard]] std::size_t len() const noexcept {
        std::size_t length = 0;
        for (auto* temp = head; temp; temp = temp->next) {
            ++length;
        }
        return length;
    }
};

