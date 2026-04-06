#include <iostream>
#include "Lab-assignments/Assignment-1/Q-1.hpp"
#include <vector>
#include <string>
#include <cmath>
#include <iomanip>

int main() {
    // Test the simulate function from Q-1.cpp (DLL version)
    std::cout << "=== Assignment 1 - Q1 Test ===\n\n";

    std::vector<Contestant> contestants = {
        Contestant("Contestant A", 1, "Country A"),
        Contestant("Contestant B", 2, "Country B"),
        Contestant("Contestant C", 3, "Country C"),
        Contestant("Contestant D", 4, "Country D"),
        Contestant("Contestant E", 5, "Country E"),
        Contestant("Contestant F", 6, "Country F"),
        Contestant("Contestant G", 7, "Country G"),
        Contestant("Contestant H", 8, "Country H")
    };

    int N = 4; // Number of contestants per heat
    int M = 2; // Number of top performers to select from each heat

    auto winners = simulate(contestants, N, M);
    std::cout << "\n=== Simulate Heat Test (DLL version from Q-1.cpp) ===\n";
    const char* Medals[] = {"Gold", "Silver", "Bronze"};
    for (size_t i = 0; i < winners.size() && i < 3; ++i) {
        std::cout << Medals[i] << ": " << winners[i].name
                  << " (Chest " << winners[i].chest_number << ", "
                  << winners[i].country << ", Time: " << std::fixed << std::setprecision(2)
                  << winners[i].time << ")\n";
    }

    return 0;
}

