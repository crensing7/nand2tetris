from Not import Not 
from And import And
from Or import Or

def Xor(x,y):
    return Or(And(x,Not(y)),And(Not(x),y))
