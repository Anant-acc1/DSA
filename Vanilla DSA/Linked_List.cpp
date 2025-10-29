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
    SLL() : head(nullptr) {}

    ~SLL() {
        clear();
    }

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
        Lst_Node<T>* temp = head;
        while (temp->next) {
            temp = temp->next;
        }
        temp->next = new_node;
    }

    bool remove(const T& data) {
        if (!head) return false;

        if (head->data == data) {
            Lst_Node<T>* temp = head;
            head = head->next;
            delete temp;
            return true;
        }

        Lst_Node<T>* current = head;
        while (current->next && current->next->data != data) {
            current = current->next;
        }

        if (current->next) {
            Lst_Node<T>* temp = current->next;
            current->next = temp->next;
            delete temp;
            return true;
        }
        return false;
    }

    [[nodiscard]] bool find(const T& data) const {
        Lst_Node<T>* temp = head;
        while (temp) {
            if (temp->data == data) return true;
            temp = temp->next;
        }
        return false;
    }

    [[nodiscard]] bool empty() const {
        return head == nullptr;
    }

    void display() const {
        if (empty()) {
            std::cout << "List is empty" << std::endl;
            return;
        }
        std::cout << "Head -> ";
        Lst_Node<T>* temp = head;
        while (temp) {
            std::cout << temp->data << " -> ";
            temp = temp->next;
        }
        std::cout << "None" << std::endl;
    }

    void clear() {
        Lst_Node<T>* current = head;
        while (current) {
            Lst_Node<T>* next = current->next;
            delete current;
            current = next;
        }
        head = nullptr;
    }

    // Disable copy
    SLL(const SLL&) = delete;
    SLL& operator=(const SLL&) = delete;
};

template<typename T>
class DLL {
    Lst_Node<T>* head;
    Lst_Node<T>* tail;
public:
    DLL() : head(nullptr), tail(nullptr) {}

    ~DLL() {
        clear();
    }

    void clear() {
        Lst_Node<T>* current = head;
        while (current) {
            Lst_Node<T>* next = current->next;
            delete current;
            current = next;
        }
        head = tail = nullptr;
    }

    void insert_head(const T& data) {
        auto* new_node = new Lst_Node<T>(data);
        if (!head) {
            head = tail = new_node;
        } else {
            new_node->next = head;
            head->prev = new_node;
            head = new_node;
        }
    }

    void insert_tail(const T& data) {
        auto* new_node = new Lst_Node<T>(data);
        if (!tail) {
            head = tail = new_node;
        } else {
            tail->next = new_node;
            new_node->prev = tail;
            tail = new_node;
        }
    }

    bool remove(const T& data) {
        if (!head) return false;

        Lst_Node<T>* current = head;
        while (current && current->data != data) {
            current = current->next;
        }

        if (!current) return false;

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
        Lst_Node<T>* temp = head;
        while (temp) {
            if (temp->data == data) return true;
            temp = temp->next;
        }
        return false;
    }

    [[nodiscard]] bool empty() const {
        return head == nullptr;
    }

    void display() const {
        if (empty()) {
            std::cout << "List is empty" << std::endl;
            return;
        }
        std::cout << "Head <-> ";
        Lst_Node<T>* temp = head;
        while (temp) {
            std::cout << temp->data << " <-> ";
            temp = temp->next;
        }
        std::cout << "Tail" << std::endl;
    }

    // Disable copy
    DLL(const DLL&) = delete;
    DLL& operator=(const DLL&) = delete;
};
