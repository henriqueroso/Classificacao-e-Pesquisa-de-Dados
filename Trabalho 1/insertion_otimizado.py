def insertion_otimizado(arr):
    for i in range(1, len(arr)):
        valor = arr[i]

        if arr[i] >= arr[i - 1]:
            continue

        j = i - 1
        while j >= 0 and arr[j] > valor:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = valor

    return arr

# Tempo: 0.20s (-60.00%)
# Melhor O(n) | Médio O(n²) | Pior O(n²)