"""
Bubble Sort Algorithm Implementation

Time Complexity: O(n²) in worst and average case, O(n) in best case
Space Complexity: O(1)

The bubble sort algorithm repeatedly steps through the list, compares adjacent 
elements and swaps them if they are in the wrong order. The pass through the 
list is repeated until the list is sorted.
"""

def bubble_sort(arr):
    """
    Sorts an array using bubble sort algorithm.
    
    Args:
        arr: List of comparable elements
        
    Returns:
        List: Sorted array in ascending order
        
    Time Complexity: O(n²)
    Space Complexity: O(1)
    """
    if not arr:
        return arr
    
    n = len(arr)
    
    # Traverse through all array elements
    for i in range(n):
        # Flag to optimize - if no swaps occur, array is sorted
        swapped = False
        
        # Last i elements are already in place
        for j in range(0, n - i - 1):
            # Swap if the element found is greater than the next element
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # If no two elements were swapped, array is sorted
        if not swapped:
            break
    
    return arr


def bubble_sort_optimized(arr):
    """
    Optimized version of bubble sort with early termination.
    
    Args:
        arr: List of comparable elements
        
    Returns:
        List: Sorted array in ascending order
    """
    if not arr:
        return arr
    
    n = len(arr)
    
    for i in range(n):
        swapped = False
        
        # Reduce the range as the largest element bubbles to the end
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        
        # Early termination if no swaps occurred
        if not swapped:
            break
    
    return arr


# Example usage and demonstration
if __name__ == "__main__":
    # Test cases
    test_arrays = [
        [64, 34, 25, 12, 22, 11, 90],
        [5, 1, 4, 2, 8],
        [1, 2, 3, 4, 5],  # Already sorted
        [5, 4, 3, 2, 1],  # Reverse sorted
        [],               # Empty array
        [42],             # Single element
    ]
    
    for i, arr in enumerate(test_arrays, 1):
        original = arr.copy()
        sorted_arr = bubble_sort(arr.copy())
        
        print(f"Test {i}:")
        print(f"  Original: {original}")
        print(f"  Sorted:   {sorted_arr}")
        print(f"  Correct:  {sorted(original) == sorted_arr}")
        print()