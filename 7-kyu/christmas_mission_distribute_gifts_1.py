def distribute_gifts(wishes):
    def is_prime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        i = 3
        while i * i <= n:
            if n % i == 0:
                return False
            i += 2
        return True
    
    def biggest_factor(n):
        for i in range(n // 2, 1, -1):
            if n % i == 0:
                return i
        return 1
    
    total = 0
    for w in wishes:
        if w == 1 or is_prime(w):
            total += w
        else:
            total += biggest_factor(w)
    return total