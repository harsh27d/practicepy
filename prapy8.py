
arr = [70, 20, 90, 10, 60, 30, 80, 40]
n = len(arr)

for i in range(n):
    for j in range(n-i-1):
        if arr[j] > arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]
print("Sorted Array:", arr)
