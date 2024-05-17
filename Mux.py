from Not import Not
from And import And
from Or import Or

def Mux(x,y,z):
	return Or(And(x, Not(z)), And(y, z))
