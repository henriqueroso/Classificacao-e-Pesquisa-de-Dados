def bucket_sort(arr):
    bucket_count = len(arr)
    buckets = [[] for _ in range(bucket_count)]

    max_val = max(arr)

    for num in arr:
        index = int(num / (max_val + 1) * bucket_count)
        buckets[index].append(num)

    resultado = []
    for bucket in buckets:
        resultado.extend(sorted(bucket))

    return resultado
    
# Tempo: 0.06s (-88.00%)
# Melhor O(n + k) | Médio O(n + k) | Pior O(n²)