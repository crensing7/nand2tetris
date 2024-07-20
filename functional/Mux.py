from Not import Not
from And import And
from Or import Or

def Mux(in1, in2, sel):
    out = '' 
    for sub1, sub2 in zip(str(in1), str(in2)):
        out += Or(And(sub1, Not(sel)), And(sub2, sel))
    return out
