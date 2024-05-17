from Not import Not
from And import And
from Or import Or

def Dmux(x,y):
    a = And(x, Not(y))
    b = And(x, y)
    return a, b
