#Quick using the function
def partition(a,low,high):
    pivot = a[low]
    i = low +1
    j = high 
    while True:
        if i <= high and a[i]<=pivot:
            i+=1
        while a[j]>=pivot:
            j-=1
        while i>=j:
            break 
        a[i],a[j]=a[j],a[i]
    a[low],a[j]=a[j],a[low]
    return j
def quick_sort(a , high , low):
    if low<=high:
        p = partition(a,low,high)
        quick_sort(a,low,p-1)
        quick_sort(a,p+1,high)
        
 
a = [28, 17, 44, 5, 10, 81, 11,12,81]
print("Given aay:", a)
quick_sort(a, 0, len(a)-1)
print("Sorted aay:", a)