cmake_minimum_required(VERSION 4.0)
project(DSA)

set(CMAKE_CXX_STANDARD 20)

add_executable(DSA main.cpp
        "Vanilla DSA/Binary_Tree.cpp"
        "Vanilla DSA/Linked_List.cpp"
        "Vanilla DSA/Priority_Queue.cpp"
        "Vanilla DSA/Queue.cpp"
        "Vanilla DSA/Stack.cpp")
