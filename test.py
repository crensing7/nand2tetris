from Nand import Nand
from And import And


print(Nand(And(1, 1), 1))
print(Nand(And(0, 1), 1))
print(Nand(And(1, 0), 1))
print(Nand(And(1, 1), 0))
print(Nand(And(0, 0), 1))
print(Nand(And(1, 0), 0))
print(Nand(And(0, 1), 0))
print(Nand(And(0, 0), 0))
