from Not import Not


def Not16(in1):
    result = []
    for sub1 in in1:
        result.append(str(Not(sub1)))
    out = ''.join(result)
    return out
