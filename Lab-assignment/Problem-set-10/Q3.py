def insertion_sort(l):
    n = len(l)
    print(f"Insert {l[0]}: [{l[0]}]")
    for i in range(1, n):
        print(f"Insert {l[i]}: compare ", end="")
        key = l[i]
        j = i - 1
        while j >= 0 and l[j] > key:
            print(f"{key}<{l[j]} shift", end="")
            l[j + 1] = l[j]
            j -= 1
            if j > 0:
                print(", ", end="")
        if j == i - 1:
            print(f"{key}>{l[j]}, no shift", end="")
        elif j >= 0:
            if j == 0:
                print(", ", end="")
            print(f"{key}>{l[j]} no shift", end="")
        l[j + 1] = key
        print(f" -> {l[:i + 1]}")

    return l

arr = [38 , 27 , 43 , 3 , 9 , 82 , 10]
print(f"Sorted array: {insertion_sort(arr)}")
print("Time Complexity: O(n ^ 2), Space: O(1)")