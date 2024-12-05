import sys
from conv import d2b
import trans

with open(f'{sys.argv[1]}') as iFile:
    code = [line.strip() for line in iFile.readlines()]

with open (f'{sys.argv[2]}', 'w') as oFile:
    for instruction in code:
        output = [] 
        if instruction[0] == '@': 
            output += d2b(instruction[1])
        if '=' in instruction:
            output += ['1', '1', '1']
            temp = (instruction.replace('=', ' ').replace(';', ' ')).split()
            dest, comp = temp[0], temp[1]  
            if 'm' in comp:
                output += ['1']
            else:
                output += ['0']
            output += trans.transComp(comp)
            output += trans.transDest(dest)
            if ';' in instruction:
                jump = temp[2]
                output += trans.transJump(jump)
            else:
                output += ['0', '0', '0']
        oFile.writelines(output)
        oFile.writelines('\n')
    

