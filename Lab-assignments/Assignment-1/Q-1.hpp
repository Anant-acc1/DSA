#pragma once

#include <iostream>
#include <string>
#include <random>
#include <vector>
#include <algorithm>
#include <cmath>

class Contestant {
public:
    std::string name;
    int chest_number;
    std::string country;
    float time;

    Contestant() : name(""), chest_number(0), country(""), time(0.0f) {}

    Contestant(const std::string& n, int cn, const std::string& c, float t = 0.0f)
        : name(n), chest_number(cn), country(c), time(t) {}

    void print() const {
        std::cout << "Name: " << name << ", Chest number: " << chest_number
                  << ", Country: " << country << ", Time: " << time << "\n";
    }
};

class DLL_Node {
public:
    Contestant* contestant;
    DLL_Node* next;
    DLL_Node* prev;

    explicit DLL_Node(const Contestant& c)
        : contestant(new Contestant(c)), next(nullptr), prev(nullptr) {}

    ~DLL_Node() {
        delete contestant;
    }
};

class DLL {
public:
    DLL_Node* head;
    DLL_Node* tail;

    DLL() : head(nullptr), tail(nullptr) {}

    ~DLL() {
        clear();
    }

    DLL(const DLL&) = delete;
    DLL& operator=(const DLL&) = delete;

    void clear() noexcept {
        DLL_Node* current = head;
        while (current) {
            DLL_Node* next = current->next;
            delete current;
            current = next;
        }
        head = tail = nullptr;
    }

    void append(const Contestant& c) {
        auto* new_node = new DLL_Node(c);
        if (!head) {
            head = tail = new_node;
        } else {
            tail->next = new_node;
            new_node->prev = tail;
            tail = new_node;
        }
    }

    void sort_by_time() noexcept {
        if (!head || !head->next) {
            return;
        }

        for (DLL_Node* i = head; i != nullptr; i = i->next) {
            DLL_Node* minNode = i;
            for (DLL_Node* j = i->next; j != nullptr; j = j->next) {
                if (j->contestant->time < minNode->contestant->time) {
                    minNode = j;
                }
            }
            if (minNode != i) {
                std::swap(i->contestant, minNode->contestant);
            }
        }
    }

    [[nodiscard]] std::vector<Contestant> get_top_performers(int M) const {
        std::vector<Contestant> top;
        const DLL_Node* current = head;

        int i = 0;
        while (i < M && current) {
            top.push_back(*current->contestant);
            current = current->next;
            i++;
        }

        return top;
    }
};

inline std::vector<Contestant> simulate(std::vector<Contestant> contestants, int N, int M) {
    std::random_device rd;
    std::mt19937 gen(rd());
    std::uniform_real_distribution<float> dis(9.0f, 12.0f);

    for (auto& c : contestants) {
        float random_time = dis(gen);
        c.time = std::round(random_time * 100.0f) / 100.0f;
    }

    if (contestants.size() <= static_cast<size_t>(N)) {
        DLL heat;
        for (const auto& c : contestants) {
            heat.append(c);
        }
        heat.sort_by_time();
        return heat.get_top_performers(3);
    }

    std::vector<Contestant> next_round_contestants;
    for (size_t i = 0; i < contestants.size(); i += N) {
        size_t end = std::min(i + N, contestants.size());
        DLL heat;
        for (size_t j = i; j < end; ++j) {
            heat.append(contestants[j]);
        }
        heat.sort_by_time();

        int take = std::min(M, static_cast<int>(end - i));
        auto top = heat.get_top_performers(take);
        next_round_contestants.insert(next_round_contestants.end(), top.begin(), top.end());
    }

    return simulate(std::move(next_round_contestants), N, M);
}

