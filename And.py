from Nand import Nand
from Not import Not


def And(in1, in2):
    return Not(Nand(in1, in2))
