def merge_arrays(a, b):
    result = []
    n = max(len(a), len(b))
    for i in range(n):
        if i < len(a):
            result.append(a[i])
        if i < len(b):
            result.append(b[i])
    return result