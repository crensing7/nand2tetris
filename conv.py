def b2d(line):
    d = 0 
    for power, bit in enumerate(reversed(line)):
        d += bit * (2 ** power) 
    return d      
