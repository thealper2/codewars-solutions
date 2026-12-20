def danspower(n: int, p: int) -> int:
    result = n ** p
    if result % 2 == 1:
        result = round(result, -1)
    return result