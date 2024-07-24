from DFF import DFF
from Mux import Mux


class Bit():
    def __init__(self):
        self.dff = DFF()
        self.mux = 0 

    def update(self, in1, load, clock):
        in2 = self.dff.slave.state()[0] 
        self.mux = Mux(in2, in1, load) 
        self.dff.update(self.mux, clock) 

    def state(self):
        return self.dff.state()[0]


def test():
    bit = Bit()
    tick = 0
    while True:
        if tick == 0:
            d = input('Input: ')
            load = input('Load?: ')
        else:
            d = bit.dff.master.state()[0]
            print(bit.state())
        bit.update(d, load, tick)
        tick = 1 - tick

if __name__ == '__main__':
    test()
