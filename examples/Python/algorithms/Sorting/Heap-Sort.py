from generator import generate

def down_heap(l, i, heap_size):
    lc = i * 2 + 1
    rc = i * 2 + 2
    max_index = i
    if lc < heap_size and l[lc] > l[max_index]:
        max_index = lc
    if rc < heap_size and l[rc] > l[max_index]:
        max_index = rc
    if max_index != i:
        l[i], l[max_index] = l[max_index], l[i]
        down_heap(l, max_index, heap_size)

def heap_sort(l):
    n = len(l)
    # Build max heap
    for i in range(n // 2 - 1, -1, -1):
        down_heap(l, i, n)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        l[0], l[i] = l[i], l[0]
        down_heap(l, 0, i)

    return l

lst = generate(10, 20, 1, 100)
print(lst)
print(heap_sort(lst))