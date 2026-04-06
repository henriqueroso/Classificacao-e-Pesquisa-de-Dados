def shell_sort(arr):
    n = len(arr)
    gap = n // 2

    while gap > 0:
        for i in range(gap, n):
            valor = arr[i]
            j = i

            while j >= gap and arr[j - gap] > valor:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = valor

        gap //= 2

    return arr

# Tempo: 0.06s (-88.00%)
# Melhor O(n log n) | Médio O(n^1.5) | Pior O(n²)