class memory:
    def __init__(self, size):
        self.selected = 0
        self.array = [[0 for _ in range(16)] for i in range(size)]

    def state(self):
        return self.array[self.selected]

    def update(self, word):
        self.array[self.selected] = word

    def select(self, address):
        self.selected = address

    def next(self):
        self.selected += 1
        
    def full(self):
        for i in self.array:
            print(i)





mem = memory(8)
word = [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
word2 = [1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
word3 = [1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

print(mem.selected)
mem.next()
