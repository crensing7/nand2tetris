from Xor import Xor
from And import And


def Inc(in1):
	rev1 = in1[::-1]
	carry = 1
	result = ''
	for bit in rev1:
		sub1 = Xor(bit, carry)
		carry = And(bit, carry)
		result += sub1	
	out = result[::-1]
	return out



x = '111111111111011'

print(Inc(x))
