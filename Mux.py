from Not import Not
from And import And
from Or import Or


def Mux(input1, input2, sel):
	return str(Or(And(input1, Not(sel)), And(input2, sel)))
