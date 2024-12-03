from alu import alu
from mem import memory
from conv import b2d


class cpu:
    def __init__(self, rom, ram):
        self.dReg = memory(1)
        self.aReg = memory(1)
        self.pc   = 0 
        self.rom  = memory(rom)
        self.ram  = memory(ram)
        
       
    def reset(self): 
        self.rom.load()


    def fetch(self):
        self.rom.addr(self.pc) 
        instruction = self.rom.state()
        mode = instruction[0]
        self.pc += 1
        return instruction, mode


    def aInst(self, instruction):
        print(f'A Instruction: {instruction}')
        self.aReg.update([0] + instruction[1:])
        self.rom.addr(b2d(instruction[1:]))
        self.ram.addr(b2d(instruction[1:]))
        
   
    def cInst(self, instruction):
        switch  = instruction[3]
        control = instruction[4:10]
        dest    = instruction[10:13]
        jump    = instruction[13:16]
        print(f'C Instruction: {switch}, {control}, {dest}, {jump}')
        a = []
        if switch == 0:
            a = self.aReg.state()
        else:
            a = self.ram.state()
        d = self.dReg.state()
        out, zr, ng = alu(d, a, control)
        print(f'Computation: {out}, {ng}, {zr}, {1 - (ng & zr)}')

        ## Dest
        if dest[0]:
            self.aReg.update(out)
        if dest[1]:
            self.dReg.update(out)
        if dest[2]: 
            self.ram.update(out)

        ## Jump
        condition = 0
        if jump[0]:
            condition |= ng
        if jump[1]:
            condition |= zr
        if jump[2]:
            condition |= 1 - (ng & zr)
        if condition > 0:
            self.pc = b2d(self.aReg.state())


        
    def execute(self, instruction, mode):
        if mode == 0:
            self.aInst(instruction)
        if mode == 1:
            self.cInst(instruction)
            
   
 
cpu = cpu(16, 8)      
cpu.reset()
while True:
    print('-' * 80)
    print(f'PC: {cpu.pc + 1}')
    instruction, mode = cpu.fetch()
    cpu.execute(instruction, mode)
    print('A Register')
    print(cpu.aReg.state())
    print('D Register')
    print(cpu.dReg.state())
    print('ROM Select')
    print(cpu.rom.selected)
    print('RAM Select')
    print(cpu.ram.selected)
    print('RAM')
    cpu.ram.full()
    next = input('Continue? ')




## areg not maintaining state
## better debug, print inst for each a and c
## implement jump, fuck







