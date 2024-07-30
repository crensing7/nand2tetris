<<<<<<< HEAD
<<<<<<< HEAD
from Not import Not
<<<<<<< HEAD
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
=======
from Adder import Adder
>>>>>>> 95e790e (removed 16 bit variants and made it so all gates take infinite input length)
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

<<<<<<< HEAD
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
=======
	return out, zr, ng
>>>>>>> 95e790e (removed 16 bit variants and made it so all gates take infinite input length)
=======
from Not import Not
from Adder import Adder
from And import And
from Mux import Mux
from Or import Or
=======
from Gates import Not, And, Or, Mux, Adder

def ALU(a, b, ctrl):

    ## Extract control values	
    zx = ctrl[0] 
    nx = ctrl[1]  
    zy = ctrl[2] 
    ny = ctrl[3] 
    ff = ctrl[4] 
    no = ctrl[5] 

    ## Zero and Negate X
    xmid = [] 
    for bit in a:
        z = Mux([bit, 0], zx)
        n = Mux([z, Not(z)], nx)
        xmid.append(n)
    print(xmid)

    ## Zero and Negate Y
    ymid = [] 
    for bit in b:
        z = Mux([bit, 0], zy)
        n = Mux([z, Not(z)], ny)
        ymid.append(n)
    print(ymid)
    
    ## And/ Add/ Final Mux 
    fn = []
    for i, j in zip(xmid, ymid):
        fn.append(And(i, j))
    fa = Adder(xmid, ymid) 
    f = []
    for i, j in zip(fn, fa):
        f.append(Mux([i, j], ff))

    ## Invert output
    out = []
    for i in f:
        out.append(Mux([i, Not(i)], no))

    ## Output checks for zero or negative 
    zrTemp = 0
    for bit in out[::-1]:
        zrTemp = Or(bit, zrTemp)
    zr = [Not(zrTemp)]
    ng = [And(out[0], 1)]

    return out + zr + ng 

def test():
    a = [0, 1, 1, 1, 0, 0, 0, 0]
    b = [0, 0, 1, 0, 0, 0, 0, 0]
    ctrl = [0, 0, 0, 0, 0, 0]
    print(ALU(a, b, ctrl))

if __name__ == '__main__':
    test()

>>>>>>> 3c6a8cd (moved add functions to module, reworked to use binary instead of strings)








<<<<<<< HEAD
	return out, zr, ng
>>>>>>> dc96bc9 (changed songDL)
=======
>>>>>>> 3c6a8cd (moved add functions to module, reworked to use binary instead of strings)
