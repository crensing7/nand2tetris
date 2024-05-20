from Mux import Mux
from Mux16 import Mux16


def Mux4Way16(in1, in2, in3, in4, sel):
    first = sel[0]
    second = sel[1]
    out1 = Mux16(in1, in3, first) 
    out2 = Mux16(in2, in4, first) 
    outFinal = Mux16(out1, out2, second)
    return outFinal
