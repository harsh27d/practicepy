
arr = [10, 50, 20, 40, 30]

n = len(arr)

for i in range(n):
    for j in range(n-i-1):
        if arr[j] < arr[j+1]:
            arr[j], arr[j+1] = arr[j+1], arr[j]

print("Descending array:", arr)
