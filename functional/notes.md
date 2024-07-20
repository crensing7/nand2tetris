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
- 






