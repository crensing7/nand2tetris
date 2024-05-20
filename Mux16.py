from Mux import Mux


def Mux16(in1, in2, sel):
    result = []
    for sub1, sub2 in zip(in1, in2):
        result.append(str(Mux(sub1, sub2, sel)))
    out = ''.join(result)
    return out
