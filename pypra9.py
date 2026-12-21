
arr = [10, 80, 30, 90, 40, 50, 70]

n = len(arr)

for i in range(1, n):
    key = arr[i]
    j = i - 1

    while j >= 0 and arr[j] > key:
        arr[j+1] = arr[j]
        j = j - 1

    arr[j+1] = key

print("Sorted Array:", arr)
