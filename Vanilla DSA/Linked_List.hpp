#pragma once

#include <cstddef>
#include <iostream>

template<typename T>
class Lst_Node {
public:
    T data;
    Lst_Node* next;
    Lst_Node* prev;

    explicit Lst_Node(const T& val) : data(val), next(nullptr), prev(nullptr) {}
};

template<typename T>
class SLL {
    Lst_Node<T>* head;

public:
    SLL() noexcept : head(nullptr) {}

    ~SLL() {
        clear();
    }

    SLL(const SLL&) = delete;
    SLL& operator=(const SLL&) = delete;

    void insert_head(const T& data) {
        auto* new_node = new Lst_Node<T>(data);
        new_node->next = head;
        head = new_node;
    }

    void insert_tail(const T& data) {
        auto* new_node = new Lst_Node<T>(data);
        if (!head) {
            head = new_node;
            return;
        }

        auto* temp = head;
        while (temp->next) {
            temp = temp->next;
        }
        temp->next = new_node;
    }

    bool remove(const T& data) {
        if (!head) {
            return false;
        }

        if (head->data == data) {
            auto* temp = head;
            head = head->next;
            delete temp;
            return true;
        }

        auto* current = head;
        while (current->next && current->next->data != data) {
            current = current->next;
        }

        if (current->next) {
            auto* temp = current->next;
            current->next = temp->next;
            delete temp;
            return true;
        }
        return false;
    }

    [[nodiscard]] bool find(const T& data) const {
        for (auto* temp = head; temp; temp = temp->next) {
            if (temp->data == data) {
                return true;
            }
        }
        return false;
    }

    [[nodiscard]] bool empty() const noexcept {
        return head == nullptr;
    }

    [[nodiscard]] std::size_t len() const noexcept {
        std::size_t length = 0;
        for (auto* temp = head; temp; temp = temp->next) {
            ++length;
        }
        return length;
    }

    void display() const {
        if (empty()) {
            std::cout << "List is empty" << std::endl;
            return;
        }

        std::cout << "Head -> ";
        for (auto* temp = head; temp; temp = temp->next) {
            std::cout << temp->data << " -> ";
        }
        std::cout << "None" << std::endl;
    }

    void clear() noexcept {
        auto* current = head;
        while (current) {
            auto* next = current->next;
            delete current;
            current = next;
        }
        head = nullptr;
    }
};

template<typename T>
class DLL {
    Lst_Node<T>* head;
    Lst_Node<T>* tail;

public:
    DLL() noexcept : head(nullptr), tail(nullptr) {}

    ~DLL() {
        clear();
    }

    DLL(const DLL&) = delete;
    DLL& operator=(const DLL&) = delete;

    void insert_head(const T& data) {
        auto* new_node = new Lst_Node<T>(data);
        new_node->next = head;
        if (head) {
            head->prev = new_node;
        } else {
            tail = new_node;
        }
        head = new_node;
    }

    void insert_tail(const T& data) {
        auto* new_node = new Lst_Node<T>(data);
        new_node->prev = tail;
        if (!tail) {
            head = tail = new_node;
            return;
        }

        tail->next = new_node;
        tail = new_node;
    }

    bool remove(const T& data) {
        auto* current = head;
        while (current && current->data != data) {
            current = current->next;
        }

        if (!current) {
            return false;
        }

        if (current->prev) {
            current->prev->next = current->next;
        } else {
            head = current->next;
        }

        if (current->next) {
            current->next->prev = current->prev;
        } else {
            tail = current->prev;
        }

        delete current;
        return true;
    }

    [[nodiscard]] bool find(const T& data) const {
        for (auto* temp = head; temp; temp = temp->next) {
            if (temp->data == data) {
                return true;
            }
        }
        return false;
    }

    [[nodiscard]] bool empty() const noexcept {
        return head == nullptr;
    }

    [[nodiscard]] std::size_t len() const noexcept {
        std::size_t length = 0;
        for (auto* temp = head; temp; temp = temp->next) {
            ++length;
        }
        return length;
    }

    void display() const {
        if (empty()) {
            std::cout << "List is empty" << std::endl;
            return;
        }

        std::cout << "Head <-> ";
        for (auto* temp = head; temp; temp = temp->next) {
            std::cout << temp->data << " <-> ";
        }
        std::cout << "Tail" << std::endl;
    }

    void clear() noexcept {
        auto* current = head;
        while (current) {
            auto* next = current->next;
            delete current;
            current = next;
        }
        head = nullptr;
        tail = nullptr;
    }
};

