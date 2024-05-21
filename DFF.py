dff_state = '0'
def DFF(x):
	global dff_state
	y = dff_state
	dff_state = x
	return y


print(DFF(1))
print(DFF(0))
print(DFF(0))
print(DFF(1))
print(DFF(0))
print(DFF(1))

