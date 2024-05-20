mem = '0'
def DFF(x):
	y = mem
	mem = x
	return y


print(DFF(1))
print(DFF(0))
print(DFF(0))
print(DFF(1))
print(DFF(0))
print(DFF(1))

