def all_subarrays(arr):
    n = len(arr)
    subarrays = []
    for i in range(n):
        for j in range(i, n):
            subarrays.append(arr[i:j+1])
    return subarrays
arr = [1, 2, 3]
print(all_subarrays(arr))
