from Dmux import Dmux
from And import And
from Not import Not

def Dmux4Way(x, y):
    first = y[0]
    second = y[1]
    upper, lower = Dmux(x, second)
    out1, out3 = Dmux(upper, first)
    out2, out4 = Dmux(lower, first)
    return (out1, out2, out3, out4)
