from Or import Or

def Or16(x,y):
    result = []
    for i, j in zip(x, y):
        result.append(str(Or(i, j)))
    out = ''.join(result)
    return out
