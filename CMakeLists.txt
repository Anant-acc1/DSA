cmake_minimum_required(VERSION 4.0)
project(DSA LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 20)

add_executable(DSA main.cpp)

target_sources(DSA PRIVATE
	"Vanilla DSA/Stack.hpp"
	"Vanilla DSA/Queue.hpp"
	"Vanilla DSA/Priority_Queue.hpp"
	"Vanilla DSA/Linked_List.hpp"
	"Vanilla DSA/Binary_Tree.hpp"
)

