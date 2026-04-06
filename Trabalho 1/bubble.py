def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(n - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# Tempo: 0.50s (0.00%)
# Melhor O(n²) | Médio O(n²) | Pior O(n²)