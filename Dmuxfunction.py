from Not import Not
from And import And
from Or import Or


def Dmux(in1, sel):
    out1 = And(in1, Not(sel))
    out2 = And(in1, sel)
    return out1, out2
