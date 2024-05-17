from Not import Not

def Not16(x):
    result = []
    for i in x:
        result.append(str(Not(i)))
    out = ''.join(result)
    return out
