def flip_pairs(nums):
    result = list(nums)
    for i in range(0, len(result) - 1, 2):
        if (i // 2) % 2 == 0:
            result[i], result[i + 1] = result[i + 1], result[i]
    return result