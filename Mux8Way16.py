from Mux16 import Mux16
from Mux4Way16 import Mux4Way16


def Mux8Way16(in1, in2, in3, in4, in5, in6, in7, in8, sel):
    first = sel[0]                                     
    second = sel[1]
    third = sel[2]
    out1 = Mux4Way16(in1, in3, in5, in7, first + second) 
    out2 = Mux4Way16(in2, in4, in6, in8, first + second) 
    outFinal = Mux16(out1, out2, third)
    return outFinal
