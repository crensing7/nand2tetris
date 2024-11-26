class memory:
    def __init__(self, size):
        self.array = [[0 for _ in range(16)] for i in range(size)]

    def state(self, address):
        print(self.array[address])

    def update(self, word, address):
        self.array[address] = word
        
    def full(self):
        for i in self.array:
            print(i)





mem = memory(8)
word = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
word2 = [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
word3 = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

mem.update(word, 1)
mem.state(1)
mem.update(word2, 2)
mem.state(2)
mem.update(word3, 3)
mem.state(3)

print()
mem.full()
