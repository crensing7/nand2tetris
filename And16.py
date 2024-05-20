from And import And


def And16(in1, in2):
	result = []
	for sub1, sub2 in zip(in1, in2):
		result.append(str(And(sub1, sub2)))
	out = ''.join(result)
	return out
