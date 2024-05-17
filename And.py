from Nand import Nand
from Not import Not

def And(x,y):
    return Not(Nand(x,y))
