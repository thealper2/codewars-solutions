def remove_duplication(arr: list[int]) -> list[int]:
    return [item for item in arr if arr.count(item) == 1]