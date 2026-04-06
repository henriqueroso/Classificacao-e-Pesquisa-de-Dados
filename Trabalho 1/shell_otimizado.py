def shell_otimizado(arr):
    n = len(arr)
    gap = 1

    while gap < n // 3:
        gap = 3 * gap + 1

    while gap > 0:
        for i in range(gap, n):
            valor = arr[i]
            j = i

            while j >= gap and arr[j - gap] > valor:
                arr[j] = arr[j - gap]
                j -= gap

            arr[j] = valor

        gap //= 3

    return arr

# Tempo: 0.04s (-92.00%)
# Melhor O(n log n) | Médio O(n^1.3~1.5) | Pior O(n²)