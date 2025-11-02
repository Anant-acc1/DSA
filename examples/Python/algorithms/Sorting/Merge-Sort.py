from generator import generate

def merge(left, right):
    """
    Args:
        left: sorted list from left branch
        right: sorted list from right branch
    Returns: merged sorted list
    """
    final = []
    i, j = 0, 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            final.append(left[i])
            i += 1
        else:
            final.append(right[j])
            j += 1
    if i < len(left):
        final.extend(left[i:])
    else:
        final.extend(right[j:])
    return final

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    middle = len(arr) // 2
    left = merge_sort(arr[:middle])
    right = merge_sort(arr[middle:])

    return merge(left, right)

lst = generate(100, 1000, 1, 100)

print(lst)
print(merge_sort(lst))
