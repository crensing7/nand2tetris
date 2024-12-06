import sys
from conv import d2b
import trans
from trans import symbols

labels = {}
variable = 16

with open(f'{sys.argv[1]}') as iFile:
    code = [line.strip() for line in iFile.readlines()]

with open (f'{sys.argv[2]}', 'w') as oFile:
    for index, instruction in enumerate(code):
        output = [] 
        temp = (instruction.replace('=', ' ').replace(';', ' ')).split()
        if instruction[0] == '/':
            continue
        if instruction == '':
            continue
        if instruction[0] == '(':
            labels[instruction[1:-1]] = d2b(index + 1)
            continue
        if instruction[0] == '@': 
            if not instruction[1].isalpha():
                output += d2b(instruction[1:])
            else:
                if instruction[1:] in symbols.keys():
                    output += trans.transSym(instruction[1:])
                elif instruction[1:] in labels.keys():
                    output += labels[instruction[1:]]
                else:
                    labels[instruction[1:]] = d2b(variable)
                    variable += 1
                    output += labels[instruction[1:]]
        else:
            if '=' in instruction and ';' in instruction:
                dest, comp, jump = temp[0], temp[1], temp[2]
            elif '=' in instruction:
                dest, comp = temp[0], temp[1]
                jump = 'null'
            elif ';' in instruction:
                comp, jump = temp[0], temp[1]
                dest = '0'
            output += ['1', '1', '1']
            if 'm' in comp:
                output += ['1']
            else:
                output += ['0']
            output += trans.transComp(comp)
            output += trans.transDest(dest)
            output += trans.transJump(jump)


        oFile.writelines(output)
        oFile.writelines('\n')
  

