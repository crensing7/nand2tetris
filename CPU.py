from Register import Register
from Counter import Counter

path = 'program.txt'

with open(path) as f:
    program = f.read()

print(program)

class CPU():
    def __init__(self):
        aReg = Register()
        dReg = Register()  
        counter = Counter() 

    
CPU = CPU()    
print(CPU.aReg.state())
