from Mux import Mux
from Mux16 import Mux16

def Mux4Way16(a, b, c, d, e):
    first = e[0]
    second = e[1]
    out1 = Mux16(a, c, first) 
    out2 = Mux16(b, d, first) 
    outFinal = Mux16(out1, out2, second)
    return outFinal
