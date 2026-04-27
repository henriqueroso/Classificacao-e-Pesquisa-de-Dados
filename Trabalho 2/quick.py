def quick_sort(arr):
    if len(arr) <= 1:
        return arr

    pivo = arr[0]
    menores = [x for x in arr[1:] if x <= pivo]
    maiores = [x for x in arr[1:] if x > pivo]

    return quick_sort(menores) + [pivo] + quick_sort(maiores)
    
# Tempo: 0.07s (-86.00%)
# Melhor O(n log n) | Médio O(n log n) | Pior O(n²)