from Or import Or


def Or16(in1, in2):
	result = []
	for sub1, sub2 in zip(in1, in2):
		result.append(str(Or(sub1, sub2)))
	out = ''.join(result)
	return out
