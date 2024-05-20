from Not import Not
<<<<<<< HEAD
=======
from Not16 import Not16
>>>>>>> 03705e1 (first ALU attempt)
from Add16 import Add16
from And16 import And16
from Mux import Mux
from Mux16 import Mux16


def ALU(inx, iny, ctrl):
	
	zx = ctrl[0] 
	nx = ctrl[1]  
	zy = ctrl[2] 
	ny = ctrl[3] 
	ff = ctrl[4] 
	no = ctrl[5] 

<<<<<<< HEAD
	xbitTemp = ''
	xzeroTemp = ''
	xmid = ''
	for bitx in inx:
		xbitTemp += bitx
		z = Mux(bitx, '0', zx)
		xzeroTemp += z
		n = Mux(z, Not(z), nx)
		xmid += n

	print(xmid)

	ybitTemp = ''
	yzeroTemp = ''
	ymid = ''
	for bity in iny:
		ybitTemp += bity
		z = Mux(bity, '0', zy)
		yzeroTemp += z
		n = Mux(z, Not(z), ny)
		ymid += n

	print(ymid)

	f = Mux16(And16(xmid, ymid), Add16(xmid, ymid), ff)
	print(f)

	out = ''
	noout = ''
	for bitf in f:
		out += bitf
		noout += Not(bitf)
	print(out)
	print(noout)
#		out += Mux(f, Not(f), no)
#		print(out)	




control = '000010'
=======
	xmid = ''
	for bitx in inx:
		z = Mux(bitx, '0', zx)
		n = Mux(z, Not(z), nx)
		xmid += n

	ymid = ''
	for bity in iny:
		z = Mux(bity, '0', zy)
		n = Mux(z, Not(z), ny)
		ymid += n

	f = Mux16(And16(xmid, ymid), Add16(xmid, ymid), ff)
	print(f)

	n = Mux16(f, Not16(f), no)
	print(n)


control = '000011'
>>>>>>> 03705e1 (first ALU attempt)
x = '1010101010101010'
y = '1111111111111111' 

ALU(x, y, control) 


<<<<<<< HEAD


#	xctrl = ''
#	for bitx in inx:
#		zxTemp = Mux(bitx, '0', zx)	
#		nxTemp = Mux(zx, Not(zx), nx)	
#		xctrl += str(nxTemp)
#	print(xctrl)
#
#	yctrl = ''
#	for bity in iny:
#		zyTemp = Mux(bity, '0', zy)	
#		nyTemp = Mux(zy, Not(zy), ny)	
#		yctrl += str(nyTemp)
#	print(yctrl)


#	zy = Mux(bity, 0, zy)	
#	print(f'zy {zy}')
#	ny = Mux(zy, Not(zy), ny)	
#	print(f'ny {ny}')
#
#	f = Mux(And(nx, ny), Add16(nx, ny), f)
#	print(f'f {f}')
#
#	no = Mux(f, Not(f), no)
#	print(f'no {no}')













=======
>>>>>>> 03705e1 (first ALU attempt)
