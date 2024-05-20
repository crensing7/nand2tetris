from HalfAdder import HalfAdder
from FullAdder import FullAdder


def Add16(in1, in2):
	str1 = str(in1)
	str2 = str(in2)
	base, carry = HalfAdder(str1[len(str1) - 1], str2[len(str2) - 1])
	rev1 = str1[-2::-1]
	rev2 = str2[-2::-1]
	total = str(base)
	for sub1, sub2 in zip(rev1, rev2):
		sum1, carry = FullAdder(sub1, sub2, carry)
		total += str(sum1)
	out = total[::-1]
	return(out)
