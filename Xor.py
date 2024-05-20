from Not import Not 
from And import And
from Or import Or

def Xor(input1, input2):
    return Or(And(input1, Not(input2)), And(Not(input1), input2))
