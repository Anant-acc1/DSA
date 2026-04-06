#pragma once

#include <vector>

template<typename T>
class BT_Node {
public:
    T data;
    BT_Node* left;
    BT_Node* right;
    BT_Node* parent;

    explicit BT_Node(const T& val) : data(val), left(nullptr), right(nullptr), parent(nullptr) {}
};

template<typename T>
class BT {
    BT_Node<T>* root;

    static void clear_node(BT_Node<T>* node) noexcept {
        if (!node) {
            return;
        }
        clear_node(node->left);
        clear_node(node->right);
        delete node;
    }

    static void inorder_impl(const BT_Node<T>* node, std::vector<T>& result) {
        if (!node) {
            return;
        }
        inorder_impl(node->left, result);
        result.push_back(node->data);
        inorder_impl(node->right, result);
    }

    static void preorder_impl(const BT_Node<T>* node, std::vector<T>& result) {
        if (!node) {
            return;
        }
        result.push_back(node->data);
        preorder_impl(node->left, result);
        preorder_impl(node->right, result);
    }

    static BT_Node<T>* minimum(BT_Node<T>* node) noexcept {
        while (node && node->left) {
            node = node->left;
        }
        return node;
    }

    void transplant(BT_Node<T>* u, BT_Node<T>* v) noexcept {
        if (!u->parent) {
            root = v;
        } else if (u == u->parent->left) {
            u->parent->left = v;
        } else {
            u->parent->right = v;
        }
        if (v) {
            v->parent = u->parent;
        }
    }

public:
    BT() noexcept : root(nullptr) {}

    ~BT() {
        clear();
    }

    BT(const BT&) = delete;
    BT& operator=(const BT&) = delete;

    [[nodiscard]] bool is_empty() const noexcept {
        return root == nullptr;
    }

    void insert(const T& data) {
        auto* new_node = new BT_Node<T>(data);
        if (!root) {
            root = new_node;
            return;
        }

        BT_Node<T>* current = root;
        BT_Node<T>* parent = nullptr;
        while (current) {
            parent = current;
            current = (data < current->data) ? current->left : current->right;
        }

        new_node->parent = parent;
        if (data < parent->data) {
            parent->left = new_node;
        } else {
            parent->right = new_node;
        }
    }

    BT_Node<T>* search(const T& data) const noexcept {
        auto* current = root;
        while (current) {
            if (current->data == data) {
                return current;
            }
            current = (data < current->data) ? current->left : current->right;
        }
        return nullptr;
    }

    bool remove(const T& data) {
        BT_Node<T>* node = search(data);
        if (!node) {
            return false;
        }

        if (!node->left) {
            transplant(node, node->right);
        } else if (!node->right) {
            transplant(node, node->left);
        } else {
            BT_Node<T>* successor = minimum(node->right);
            if (successor->parent != node) {
                transplant(successor, successor->right);
                successor->right = node->right;
                if (successor->right) {
                    successor->right->parent = successor;
                }
            }
            transplant(node, successor);
            successor->left = node->left;
            if (successor->left) {
                successor->left->parent = successor;
            }
        }

        delete node;
        return true;
    }

    BT_Node<T>* get_root() noexcept {
        return root;
    }

    const BT_Node<T>* get_root() const noexcept {
        return root;
    }

    std::vector<T> inorder() const {
        std::vector<T> result;
        inorder_impl(root, result);
        return result;
    }

    std::vector<T> inorder(BT_Node<T>* node) const {
        std::vector<T> result;
        inorder_impl(node, result);
        return result;
    }

    std::vector<T> preorder() const {
        std::vector<T> result;
        preorder_impl(root, result);
        return result;
    }

    std::vector<T> preorder(BT_Node<T>* node) const {
        std::vector<T> result;
        preorder_impl(node, result);
        return result;
    }

    void clear() noexcept {
        clear_node(root);
        root = nullptr;
    }
};

