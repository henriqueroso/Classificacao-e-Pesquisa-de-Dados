def bubble_otimizado(arr):
    n = len(arr)
    for i in range(n):
        trocou = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                trocou = True
        if not trocou:
            break
    return arr

# Tempo: 0.32s (-36.00%)
# Melhor O(n) | Médio O(n²) | Pior O(n²)