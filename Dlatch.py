from Nand import Nand
from Not import Not


class Dlatch():
    def __init__(self):
        self.q = '0'
        self.p = '1'

    def update(self, d, clock):
        s = Nand(d, clock) 
        r = Nand(Not(d), clock) 

        midq = Nand(s, self.p)
        midp = Nand(r, self.q)

        self.q = Nand(s, midp)
        self.p = Nand(r, midq)

    def state(self):
        return self.q, self.p

def test():
    latch = Dlatch()
    while True:
        d = input('Data: ')
        clock = input('Clock: ')
        latch.update(d, clock)
        print(latch.state())

if __name__ == '__main__':
    test()

