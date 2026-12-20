def shadok(n:int) -> str:
    if n == 0:
        return "GA"
    
    syllables = ["GA", "BU", "ZO", "MEU"]
    digits = []
    while n > 0:
        n, rem = divmod(n, 4)
        digits.append(syllables[rem])
    
    return "".join(reversed(digits))