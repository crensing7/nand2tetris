# Concepts
## Gates
- NAND
- NOT
- AND
- OR
- NOR
- XOR
## Composite
- Mux
    - Chooses between two inputs
- DMux 
    - Chooses between two outputs
## Adder
- Half
    - Adds two binary numbers, outputs sum and carry bit
    - Uses XOR + AND
- Full
    - Adds two binary strings given carry bit
    - Uses XOR + AND + MUX + NOT + OR
- Adder
    - Full addition sequence with Half and Full Adders
- ALU
    - Takes two inputs and six control bits to perform specified operation
    - Uses ADDER, NOT, AND, MUX, OR
## Time
- SRLatch
    - Latch that holds value and can be set or reset
    - Uses NAND
- DLatch
    - Variant of SRlatch that prevent double input
    - Uses NAND, NOT
- DFF (D Flip-Flop)
    - Combination of two D latches that remembers the previous state through clock cycle
    - Uses DLATCH, NOT
- Bit
    - Stores one value forever until instructed to load another value
- Register
    - Stores an array of bits that perform that same functionality
- RAM
    - An array of registers than can be addressed individually
- Counter
    - Register that can increment, load a value, reset, or output the current state
    - Used for keeping track of ALU instructions
## Machine Languages
- Elements
    - Instruction
    - Counter
    - Address
        - Read
        - Write 
### Memory
- Hierarchy
    - Registers
    - Cache
    - RAM
    - Disk
- Address Modes
    - Register
        - Add R1, R2
    - Direct
        - Add R1, M[200]
    - Indirect
        - Add R1, @A
    - Immediate
        - Add 73, R1

## Hack
- Data Memory (RAM)
- Instruction Memory (ROM)
- Central Processing Unit (CPU)
- Bus
    - Instruction
    - Data
    - Address
- Language
    - 16-bit A-instruction
        - Sets the A register to value
        - RAM[A] becomes the selected RAM register
    - 16-bit C-instructions
        - destination = computation ; jump
        - computation
            - ALU input
        - destination
            - null, M, D, MD, A, AM, AD, AMD
           
- Control
    - ROM loaded with program
    - Reset button pressed
    - Program begins running
- Registers
    - A register
        - 16-bit value for address 
    - D register
        - 16-bit value for data
    - M register
        - 16--bit RAM register addressed by A 






