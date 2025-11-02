from generator import generate
from random import randint

def quick_sort(l):
    n = len(l)
    if n <= 1:
        return l
    index = randint(0, n - 1)
    pivot = l[index]
    left = []
    right = []
    mid = []

    for i in range(n):
        if l[i] == pivot:
            mid.append(l[i])
        elif l[i] < pivot:
            left.append(l[i])
        else:
            right.append(l[i])

    final = []
    final.extend(quick_sort(left))
    final.extend(mid)
    final.extend(quick_sort(right))
    return final

lst = generate(10, 20, 1, 100)
print(lst)
print(quick_sort(lst))

def inplace_quick_sort(l, left, right):
    if left >= right:
        return

    index = randint(left, right)
    l[index], l[right] = l[right], l[index]
    pivot = l[right]

    i = left - 1
    for j in range(left, right):
        if l[j] <= pivot:
            i += 1
            l[i], l[j] = l[j], l[i]

    l[i + 1], l[right] = l[right], l[i + 1]
    pivot_pos = i + 1

    inplace_quick_sort(l, left, pivot_pos - 1)
    inplace_quick_sort(l, pivot_pos + 1, right)

inplace_quick_sort(lst, 0, len(lst) - 1)
print(lst)