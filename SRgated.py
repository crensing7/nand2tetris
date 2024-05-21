from Nand import Nand
from Not import Not


def Dlatch(d, e, q0):
	se = Nand(d, e)
	re = Nand(se, e)
	p = Nand(re, q0)
	q = Nand(se, p)
	return (q, p)



q0 = '1'

while True:
	sel = input()
	d = sel[0] 
	e = sel[1] 
	q0 = Dlatch(d, e, q0)[0]
	print(Dlatch(d, e, q0))	
