def robot(skin_scan: list[list[str]]) -> list[list[str]]:
    return [[x if x != 'X' else '*' for x in row]for row in skin_scan]