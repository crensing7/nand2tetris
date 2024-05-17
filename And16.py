from And import And

def And16(x,y):
    result = []
    for i, j in zip(x, y):
        result.append(str(And(i, j)))
    out = ''.join(result)
    return out
