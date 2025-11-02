from random import randint

def quick_sort(arr : list) -> list:
    """
    Args:
        arr: a list of numbers
    Returns: sorted list of numbers
    """
    n = len(arr)
    if n <= 1:
        return arr
    index = randint(0, n - 1)
    pivot = arr[index]
    comparison, left, right = [], [], []
    for i in arr:
        if i == pivot:
            continue
        elif i < pivot:
            left.append(i)
            comparison.append(f"{i}<{pivot}")
        else:
            right.append(i)
            comparison.append(f"{i}>{pivot}")
    print(f"Partitions: {arr} (pivot: {pivot}) -> {left} {right} pivot at index {index} (comparisons: ",end="")
    for i in range(len(comparison) - 1):
        print(comparison[i], end=", ")
    print(f"{comparison[-1]})")
    return quick_sort(left) + [pivot] + quick_sort(right)

arr = [38 , 27 , 43 , 3 , 9 , 82 , 10]
print("Quick Sort Steps:")
print(f"Sorted array: {quick_sort(arr)}")
print("Time Complexity: O(n log n) average, O(n ^ 2) worst, Space: O(log n)")