from Nand import Nand
from Not import Not
from And import And


def Dlatch(d, e, pre, clr, q0):
	se = Nand(Not(d), e)
	print(f'se = {se}')
	re = Nand(d, e)
	print(f're = {re}')
	spre = And(se, pre)
	reclr = And(re, clr)
	p = Nand(spre, q0)
	q = Nand(reclr, p)
	return (q, p)



q0 = '1'

while True:
	sel = input()
	d = sel[0] 
	e = sel[1]
	pre = sel[2]
	clr = sel[3] 
	q0 = Dlatch(d, e, pre, clr, q0)[0]
	print(Dlatch(d, e, pre, clr, q0))	
