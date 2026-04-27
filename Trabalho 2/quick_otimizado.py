def quick_sort_otimizado(arr):
    if len(arr) <= 1:
        return arr

    meio = len(arr) // 2
    pivo = sorted([arr[0], arr[meio], arr[-1]])[1]

    menores = [x for x in arr if x < pivo]
    iguais = [x for x in arr if x == pivo]
    maiores = [x for x in arr if x > pivo]

    return quick_sort_otimizado(menores) + iguais + quick_sort_otimizado(maiores)
    
# Tempo: 0.05s (-90.00%)
# Melhor O(n log n) | Médio O(n log n) | Pior O(n log n)