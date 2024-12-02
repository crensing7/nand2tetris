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
        self.aReg.update(instruction[1:])
        self.rom.addr(b2d(instruction[1:]))
        self.ram.addr(b2d(instruction[1:]))
        
   
    def cInst(self, instruction):
        switch = instruction[3]
        control = instruction[3:9]
        dest    = instruction[9:12]
        jump    = instruction[12:15]
        

        print(switch, control, dest, jump)

  
    def execute(self, mode):
        pass  
   

 
cpu = cpu(16, 8)      
cpu.reset()
instruction, mode = cpu.fetch()
print(cpu.cInst(instruction))











