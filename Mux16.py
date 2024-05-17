from Mux import Mux

def Mux16(x,y,z):
    result = []
    for i, j in zip(x, y):
        result.append(str(Mux(i, j, z)))
    out = ''.join(result)
    return out
