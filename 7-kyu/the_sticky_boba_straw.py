def boba_drunk(width, bobas):
    drank = 0
    for boba in bobas:
        if width > 0 and boba <= width:
            drank += 1
            width -= 1
        else:
            break
            
    return drank