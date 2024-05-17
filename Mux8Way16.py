from Mux16 import Mux16
from Mux4Way16 import Mux4Way16


def Mux8Way16(a, b, c, d, e, f, g, h, i):
    first = i[0]                                     
    second = i[1]
    third = i[2]
    out1 = Mux4Way16(a, c, e, g, first + second) 
    out2 = Mux4Way16(b, d, f, h, first + second) 
    outFinal = Mux16(out1, out2, third)
    return outFinal 
