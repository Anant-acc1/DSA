from generator import generate

def selection_sort(l):
    n = len(l)
    for i in range(n):
        min_index = i
        for j in range(i + 1, n):
            if l[j] < l[min_index]:
                min_index = j
        l[i], l[min_index] = l[min_index], l[i]
    return l

lst = generate(10, 20, 1, 100)
print(lst)
print(selection_sort(lst))
