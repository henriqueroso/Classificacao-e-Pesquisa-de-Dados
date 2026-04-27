def heap_sort_otimizado(arr):
    n = len(arr)

    for i in range(n // 2 - 1, -1, -1):
        heapify(arr, n, i)

    for i in range(n - 1, 0, -1):
        if arr[0] > arr[i]:
            arr[i], arr[0] = arr[0], arr[i]
            heapify(arr, i, 0)

    return arr
    
# Tempo: 0.08s (-84.00%)
# Melhor O(n log n) | Médio O(n log n) | Pior O(n log n)