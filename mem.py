import curses
import sys

class memory:
    def __init__(self, size):
        self.size = size
        self.selected = 0
        self.array = [[0 for _ in range(16)] for i in range(size)]

    def state(self):
        return self.array[self.selected]

    def update(self, word):
        self.array[self.selected] = word

    def addr(self, address):
        self.selected = address

    def next(self):
        self.selected = (self.selected + 1) % self.size
        
    def full(self):
        for index, register in enumerate(self.array):
            print(f'{index:02d}: {register}')

    def screen(self):
        screen = []
        for row in range(256):
            start = 16384 + (row * 32)
            data = self.array[start:start + 32]
            screen.append(data)
        return screen

    def load(self):
        with open(f'{sys.argv[1]}') as f:
            code = [[int(i) for i in line.strip()[:16]] for line in f.readlines()]
        for instruction in code:
            self.update(instruction)
            self.next()
        self.addr(0)


if __name__ == '__main__':
    mem = memory(24577)
    mem.load()
    print()
    print(mem.screen())




