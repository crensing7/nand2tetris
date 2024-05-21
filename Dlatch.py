from Nand import Nand
from Not import Not


def gatedSRlatch(d, e, ql, pl):
	s = d
	r = Not(d)
	re = Nand(r, e)
	se = Nand(s, e)
	q = Nand(se, pl)
	p = Nand(re, ql)
	return (q, p)


q = '1'
p = '0'
while True:
	sel = input()
	d = sel[0]
	e = sel[1]
	q, p = gatedSRlatch(d, e, q, p)
	print(gatedSRlatch(d, e, q, p))	
