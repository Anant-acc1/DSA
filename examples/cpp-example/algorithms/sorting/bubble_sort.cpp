/**
 * Bubble Sort Algorithm Implementation in C++
 * 
 * Time Complexity: O(n²) in worst and average case, O(n) in best case
 * Space Complexity: O(1)
 * 
 * The bubble sort algorithm repeatedly steps through the list, compares adjacent 
 * elements and swaps them if they are in the wrong order. The pass through the 
 * list is repeated until the list is sorted.
 */

#include <iostream>
#include <vector>
#include <algorithm>

class BubbleSort {
public:
    /**
     * Sorts a vector using bubble sort algorithm
     * 
     * @param arr Reference to vector to be sorted
     * Time Complexity: O(n²)
     * Space Complexity: O(1)
     */
    static void bubbleSort(std::vector<int>& arr) {
        if (arr.empty()) {
            return;
        }
        
        int n = arr.size();
        
        // Traverse through all array elements
        for (int i = 0; i < n; i++) {
            // Flag to optimize - if no swaps occur, array is sorted
            bool swapped = false;
            
            // Last i elements are already in place
            for (int j = 0; j < n - i - 1; j++) {
                // Swap if the element found is greater than the next element
                if (arr[j] > arr[j + 1]) {
                    std::swap(arr[j], arr[j + 1]);
                    swapped = true;
                }
            }
            
            // If no two elements were swapped, array is sorted
            if (!swapped) {
                break;
            }
        }
    }
    
    /**
     * Optimized version of bubble sort with early termination
     * 
     * @param arr Reference to vector to be sorted
     */
    static void bubbleSortOptimized(std::vector<int>& arr) {
        if (arr.empty()) {
            return;
        }
        
        int n = arr.size();
        
        for (int i = 0; i < n; i++) {
            bool swapped = false;
            
            // Reduce the range as the largest element bubbles to the end
            for (int j = 0; j < n - i - 1; j++) {
                if (arr[j] > arr[j + 1]) {
                    std::swap(arr[j], arr[j + 1]);
                    swapped = true;
                }
            }
            
            // Early termination if no swaps occurred
            if (!swapped) {
                break;
            }
        }
    }
    
    /**
     * Utility function to print vector elements
     * 
     * @param arr Vector to print
     */
    static void printArray(const std::vector<int>& arr) {
        std::cout << "[";
        for (size_t i = 0; i < arr.size(); i++) {
            std::cout << arr[i];
            if (i < arr.size() - 1) {
                std::cout << ", ";
            }
        }
        std::cout << "]";
    }
};

// Example usage and demonstration
int main() {
    // Test cases
    std::vector<std::vector<int>> testArrays = {
        {64, 34, 25, 12, 22, 11, 90},
        {5, 1, 4, 2, 8},
        {1, 2, 3, 4, 5},  // Already sorted
        {5, 4, 3, 2, 1},  // Reverse sorted
        {},               // Empty array
        {42},             // Single element
    };
    
    for (size_t i = 0; i < testArrays.size(); i++) {
        std::vector<int> original = testArrays[i];
        std::vector<int> sorted = original;
        
        BubbleSort::bubbleSort(sorted);
        
        std::cout << "Test " << (i + 1) << ":" << std::endl;
        std::cout << "  Original: ";
        BubbleSort::printArray(original);
        std::cout << std::endl;
        std::cout << "  Sorted:   ";
        BubbleSort::printArray(sorted);
        std::cout << std::endl;
        
        // Verify correctness
        std::vector<int> expected = original;
        std::sort(expected.begin(), expected.end());
        bool correct = (sorted == expected);
        std::cout << "  Correct:  " << (correct ? "true" : "false") << std::endl;
        std::cout << std::endl;
    }
    
    return 0;
}