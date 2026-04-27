def counting_sort(arr):
    max_val = max(arr)
    count = [0] * (max_val + 1)

    for num in arr:
        count[num] += 1

    resultado = []
    for i, c in enumerate(count):
        resultado.extend([i] * c)

    return resultado
    
# Tempo: 0.03s (-94.00%)
# Melhor O(n + k) | Médio O(n + k) | Pior O(n + k)