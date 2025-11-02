def merge(left : list, right : list) -> list:
    """
    Args:
        left: sorted list of left branch
        right: sorted list of right branch
    Returns: merged list containing elements of both left and right
    """
    merged_list = [] # combined list
    comparison = []
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            merged_list.append(left[i])
            comparison.append(f"{left[i]}<{right[j]}")
            i += 1
        else:
            merged_list.append(right[j])
            comparison.append(f"{left[i]}>{right[j]}")
            j += 1
    # when l1 is empty, we put the elements of l2 in the merged list directly
    if i < len(left):
        merged_list.extend(left[i:])
    # when l2 is empty, we put the elements of l1 in the merged list directly
    else:
        merged_list.extend(right[j:])
    print(f"Merge {left} and {right} -> {merged_list} (comparison: ",end="")
    for i in range(len(comparison) - 1):
        print(comparison[i], end=", ")
    print(f"{comparison[-1]})")
    return merged_list

def merge_sort(arr : list) -> list:
    n = len(arr)
    if n <= 1:
        return arr

    middle = n // 2 # find the split index for the list
    left = arr[:middle]
    right = arr[middle:]
    print(f"Divide: {arr} -> {left} and {right}")

    return merge(merge_sort(left), merge_sort(right))

print("Merge Sort Steps:")
arr = [38 , 27 , 43 , 3 , 9 , 82 , 10]
print(f"Sorted array: {merge_sort(arr)}")
print("Time Complexity: O(n log n), Space: O(n)")
