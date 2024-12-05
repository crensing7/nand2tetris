destination = {
    'd': 0b010,
    'a': 0b100, 
    'm': 0b001
}

location = {
    'gt': 0b001, 
    'eq': 0b010, 
    'ge': 0b011, 
    'lt': 0b100, 
    'ne': 0b101, 
    'le': 0b110, 
    'mp': 0b111
}

computation = {
    '0'  : 0b101010,
    '1'  : 0b111111,
    '-1' : 0b111010,
    'd'  : 0b001100,
    'a'  : 0b110000,
    'm'  : 0b110000,
    '!d' : 0b001101,
    '!a' : 0b110001,
    '!m' : 0b110001,
    '-d' : 0b001111,
    '-a' : 0b110011,
    'd+1': 0b011111,
    'a+1': 0b110111,
    'm+1': 0b110111,
    'd-1': 0b001110,
    'a-1': 0b110010,
    'm-1': 0b110010,
    'd+a': 0b000010,
    'd+m': 0b000010,
    'd-a': 0b010011,
    'd-m': 0b010011,
    'a-d': 0b000111,
    'm-d': 0b000111,
    'd&a': 0b000000,
    'd&m': 0b000000,
    'd|a': 0b010101,
    'd|m': 0b010101,
}


def transDest(word):
    out = 0b000 
    for letter in word:
        temp = destination[letter]
        out |= temp
    return format(out, '03b')


def transJump(word):
    return format(location[word[1:]], '03b')


def transComp(word):
    return format(computation[word], '06b')





if __name__ == '__main__':
    dest = 'd'
    comp = 'a-1'
    jump = 'jlt'
    
    print(transDest(dest))
    print(transComp(dest))
    print(transJump(jump))

