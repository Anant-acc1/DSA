#include <iostream>
#include <stdexcept>
#include <vector>
#include <algorithm>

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
public:
    BT() : root(nullptr) {}

    ~BT() {
        clear();
    }

    [[nodiscard]] bool is_empty() const {
        return root == nullptr;
    }

    void insert(const T& data) {
        auto* new_node = new BT_Node<T>(data);
        if (!root) {
            root = new_node;
            return;
        }
        BT_Node<T>* current = root;
        BT_Node<T>* prev = root;
        while (current) {
            prev = current;
            if (current->data > data) {
                current = current->left;
            }
            else {
                current = current->right;
            }
        }
        new_node->parent = prev;
        if (prev->data > data) {
            prev->left = new_node;
        }
        else {
            prev->right = new_node;
        }
    }

    BT_Node<T>* search(const T& data) const {
        if (!root) throw std::invalid_argument("Tree is empty");

        BT_Node<T>* current = root;
        while (current) {
            if (current->data == data) return current;

            if (current->data > data) current = current->left;

            else current = current->right;
        }
        throw std::invalid_argument("Data not found");
    }

    std::vector<T> inorder(BT_Node<T>* node) const {
        std::vector<T> result;
        if (!node) return result;
        auto left = inorder(node->left);
        result.insert(result.end(), left.begin(), left.end());
        result.push_back(node->data);
        auto right = inorder(node->right);
        result.insert(result.end(), right.begin(), right.end());
        return result;
    }

    std::vector<T> preorder(BT_Node<T>* node) const {
        std::vector<T> result;
        if (!node) return result;
        result.push_back();
        auto left = preorder(node->left);
        result.insert(result.end(), left.begin(), left.end());
        auto right = preorder(node->right);
        result.insert(result.end(), right.begin(), right.end());
        return result;
    }

    void remove(const T& data) {
        try {
            BT_Node<T>* node = search(data);
            if (!node->left && !node->right) {
                if (!node->parent) {
                    root = nullptr;
                } else {
                    if (node->parent->left == node) node->parent->left = nullptr;
                    else node->parent->right = nullptr;
                }
                delete node;
            }

            else if (!node->left and node->right) {
                if (!node->parent) {
                    root = node->right;
                    node->right->parent = nullptr;
                } else {
                    if (node->parent->left == node) node->parent->left = node->right;
                    else node->parent->right = node->right;
                    node->right->parent = node->parent;
                }
                delete node;
            }

            else if (node->left and !node->right) {
                if (!node->parent) {
                    root = node->left;
                    node->left->parent = nullptr;
                } else {
                    if (node->parent->left == node) node->parent->left = node->left;
                    else node->parent->right = node->left;
                    node->left->parent = node->parent;
                }
                delete node;
            }

            else {
                BT_Node<T>* successor = node->right;
                while (successor->left) successor = successor->left;
                node->data = successor->data;
                if (successor->parent == node) node->right = successor->right;
                else successor->parent->left = successor->right;
                if (successor->right) successor->right->parent = successor->parent;
                delete successor;
            }

        } catch ( const std::invalid_argument& ) {
            std::cout << "Data not found" << std::endl;
        }
    }

    BT_Node<T>* get_root() {
        return root;
    }

    void clear_node(BT_Node<T>* node) {
        if (!node) return;
        clear_node(node->left);
        clear_node(node->right);
        delete node;
    }

    void clear() {
        clear_node(root);
        root = nullptr;
    }
};

/*
template<typename T>
BT<T>* make_tree(const std::vector<T> inorder, const std::vector<T> preorder) {
    if (!inorder || !preorder) return nullptr;
    if (inorder.size() != preorder.size()) return nullptr;
    if (inorder.empty()) return nullptr;
    if (inorder.size() == 1) {
        return new BT_Node<T>(inorder[0]);
    }

    BT_Node<T> root = new BT_Node<T>(preorder[0]);

    auto root_pos = std::find(inorder.begin(), inorder.end(), preorder[0]);

    std::vector<T> left_inorder = std::vector<T> (inorder.begin(), root_pos);
    std::vector<T> right_inorder = std::vector<T> (root_pos + 1, inorder.end());
    std::vector<T> left_preorder = std::vector<T> (preorder.begin() + 1, root_pos);
    std::vector<T> right_preorder = std::vector<T> (root_pos + 1, preorder.end());

    root->left = make_tree(left_inorder, left_preorder);
    root->right = make_tree(right_inorder, right_preorder);

    return BT<T>(root);
}
*/