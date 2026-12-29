def partition(a, low, high):
    pivot = a[high]
    i = low - 1

    for j in range(low, high):
        if a[j] < pivot:
            i = i + 1
            a[i], a[j] = a[j], a[i]

    a[i+1], a[high] = a[high], a[i+1]
    return i + 1


def quick_sort(a, low, high):
    if low < high:
        p = partition(a, low, high)

        quick_sort(a, low, p-1)
        quick_sort(a, p+1, high)


a = [28, 17, 44, 5, 10, 81, 11]

print("Given array:", a)

quick_sort(a, 0, len(a)-1)

print("Sorted array:", a)