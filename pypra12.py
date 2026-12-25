
arr = [45, 12, 78, 23, 9, 56, 31]

print("Original Array:", arr)

for i in range(1, len(arr)):
    key = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > key:
        arr[j + 1] = arr[j]
        j = j - 1

    arr[j + 1] = key

print("Sorted Array:", arr)
