def testit(s: str) -> str:
    out = []
    for i, c in enumerate(s):
        if c.isalpha():
            base = ord('A') if c.isupper() else ord('a')
            step = -1 if i % 2 else 1
            c = chr((ord(c) - base + step) % 26 + base)
        out.append(c)
    return ''.join(out)