def selection_otimizado(arr):
    n = len(arr)
    for i in range(n):
        menor = i
        for j in range(i + 1, n):
            if arr[j] < arr[menor]:
                menor = j

        if menor != i:
            arr[i], arr[menor] = arr[menor], arr[i]

    return arr

# Tempo: 0.42s (-16.00%)
# Melhor O(n²) | Médio O(n²) | Pior O(n²)