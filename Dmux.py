from Not import Not
from And import And
from Or import Or


def Dmux(in1, in2):
    out1 = And(in1, Not(in2))
    out2 = And(in1, in2)
    return out1, out2
