def merge_sort_otimizado(arr):
    if len(arr) <= 1:
        return arr

    meio = len(arr) // 2
    esquerda = merge_sort_otimizado(arr[:meio])
    direita = merge_sort_otimizado(arr[meio:])

    if esquerda[-1] <= direita[0]:
        return esquerda + direita

    return merge(esquerda, direita)
    
# Tempo: 0.08s (-84.00%)
# Melhor O(n log n) | Médio O(n log n) | Pior O(n log n)