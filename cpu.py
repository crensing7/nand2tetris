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
        print(f'i: {instruction}')
        self.aReg.update([0] + instruction[1:])
        self.rom.addr(b2d(instruction[1:]))
        self.ram.addr(b2d(instruction[1:]))
        
   
    def cInst(self, instruction):
        switch  = instruction[3]
        control = instruction[4:10]
        dest    = instruction[10:13]
        jump    = instruction[13:16]
        a = []
        for i in range(16):
            temp = (self.aReg.state()[i] & ~switch) | (self.ram.state()[i] & switch)
            a.append(temp)
        print(f'a: {a}')

##        if switch == 0:
##            a = self.aReg.state()
##            print('a')
##            print(a)
##        else:
##            a = self.ram.state()
##            print(self.ram.selected)
##            print('m')
##            print(a)
        d = self.dReg.state()
        print(f'd: {d}')
        out, zr, ng = alu(d, a, control)
        print(f'o: {out}')
        aOut = [] 
        dOut = [] 
        mOut = [] 
        for bit in out:
            aOut.append(dest[0] & bit)
            dOut.append(dest[1] & bit)
            mOut.append(dest[2] & bit)
        self.aReg.update(aOut)
        self.dReg.update(dOut)
        self.ram.update(mOut)
        



        print(switch, control, dest, jump)

  
    def execute(self, mode):
        pass  
   

 
cpu = cpu(16, 8)      
cpu.reset()
instruction, mode = cpu.fetch()
cpu.aInst(instruction)
instruction, mode = cpu.fetch()
cpu.cInst(instruction)
instruction, mode = cpu.fetch()
cpu.aInst(instruction)
instruction, mode = cpu.fetch()
cpu.cInst(instruction)
instruction, mode = cpu.fetch()
cpu.aInst(instruction)
instruction, mode = cpu.fetch()
cpu.cInst(instruction)
print()
cpu.ram.full()



## areg not maintaining state
## better debug, print inst for each a and c
## implement jump, fuck







