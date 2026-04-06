cmake_minimum_required(VERSION 3.10)
project(DSA LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)

add_executable(DSA main.cpp
		Lab-assignments/Assignment-1/Q-1.hpp)

target_sources(DSA PRIVATE
	"Vanilla DSA/Stack.hpp"
	"Vanilla DSA/Queue.hpp"
	"Vanilla DSA/Priority_Queue.hpp"
	"Vanilla DSA/Linked_List.hpp"
	"Vanilla DSA/Binary_Tree.hpp"
)

add_executable(test_assignment1 test_assignment1.cpp)
target_sources(test_assignment1 PRIVATE
	"Lab-assignments/Assignment-1/Q-1.hpp"
)

