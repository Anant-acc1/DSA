cmake_minimum_required(VERSION 4.0)
project(DSA)

set(CMAKE_CXX_STANDARD 20)

# Main executable
add_executable(DSA main.cpp)

# Test executable for vanilla data structures
add_executable(test_vanilla_dsa test_vanilla_dsa.cpp
        "Vanilla DSA/Binary_Tree.cpp"
        "Vanilla DSA/Linked_List.cpp"
        "Vanilla DSA/Priority_Queue.cpp"
        "Vanilla DSA/Queue.cpp"
        "Vanilla DSA/Stack.cpp")

# Test executable for Assignment 1
add_executable(test_assignment1 test_assignment1.cpp
        Lab-assignments/Assignment-1/Q-1.cpp)
