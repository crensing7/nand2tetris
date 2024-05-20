from Not import Not
from Not16 import Not16
<<<<<<< HEAD
>>>>>>> 03705e1 (first ALU attempt)
=======
>>>>>>> 85e66e1 (dont fucking ever use git --amend again jesus christ)
from Add16 import Add16
from And16 import And16
from Mux import Mux
from Mux16 import Mux16
from Or import Or
from And import And


def ALU(inx, iny, ctrl):
	
	zx = ctrl[0] 
	nx = ctrl[1]  
	zy = ctrl[2] 
	ny = ctrl[3] 
	ff = ctrl[4] 
	no = ctrl[5] 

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
	out = Mux16(f, Not16(f), no)

	zrTemp = '0'
	for bitout in out[::-1]:
		zrTemp = Or(bitout, zrTemp)
	zr = Not(zrTemp)

	ng = And(out[0], 1)

	print(out, zr, ng)


<<<<<<< HEAD
control = '000011'
<<<<<<< HEAD
>>>>>>> 03705e1 (first ALU attempt)
=======
>>>>>>> 540da7c (i hate git)
x = '1010101010101010'
y = '1111111111111111' 
=======
control = '101010'
x = '0000000000010000'
y = '0000000000000011' 
>>>>>>> 7910568 (finalized ALU with zr and ng output)

ALU(x, y, control)


<<<<<<< HEAD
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
=======
>>>>>>> 540da7c (i hate git)
