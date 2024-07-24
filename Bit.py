from DFF import DFF
from Gates import Mux


class Bit():
    def __init__(self):
        self.dff = DFF()

    def update(self, in1, load, clock):
        in2 = self.dff.slave.state()[0] 
        mux = Mux([in2, in1], load) 
        self.dff.update(mux, clock) 

    def state(self):
        return self.dff.state()


def test():
    bit = Bit()
    tick = 0
    while True:
        if tick == 0:
            d = int(input('Input: '))
            load = int(input('Load?: '))
        else:
            d = bit.dff.master.state()[0]
            print(bit.state())
        bit.update(d, load, tick)
        tick = 1 - tick

if __name__ == '__main__':
    test()
