from Not import Not
from Not16 import Not16
from Add16 import Add16
from And16 import And16
from Mux import Mux
from Mux16 import Mux16
from Or import Or
from Adder import Adder
from And import And
from Mux import Mux
from Or import Or


def ALU(inx, iny, ctrl):

	## Extract control values	
	zx = ctrl[0] 
	nx = ctrl[1]  
	zy = ctrl[2] 
	ny = ctrl[3] 
	ff = ctrl[4] 
	no = ctrl[5] 

	## Zero and Negate X
	xmid = ''
	for bitx in inx:
		z = Mux(bitx, '0', zx)
		n = Mux(z, Not(z), nx)
		xmid += n

	## Zero and Negate Y
	ymid = ''
	for bity in iny:
		z = Mux(bity, '0', zy)
		n = Mux(z, Not(z), ny)
		ymid += n

	## Determine Operation and Negation
	f = Mux(And(xmid, ymid), Adder(xmid, ymid), ff)
	out = Mux(f, Not(f), no)

	## Output checks for zero or negative 
	zrTemp = '0'
	for bitout in out[::-1]:
		zrTemp = Or(bitout, zrTemp)
	zr = Not(zrTemp)
	ng = And(out[0], 1)

	print(out, zr, ng)


control = '000011'
x = '1010101010101010'
y = '1111111111111111' 
control = '101010'
x = '0000000000010000'
y = '0000000000000011' 

ALU(x, y, control)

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



