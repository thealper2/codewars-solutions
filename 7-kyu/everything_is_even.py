def ensure_even(n):
    n = int(n)
    if n > 0:
        if n % 2 == 0:
            return n
        else:
            return n + 1
    else:
        if n % 2 == 0:
            return n
        else:
            return n - 1