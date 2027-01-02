/copy this over to program.asm to assemble
NOP MAIN

CAL .LOAD

.LOOP ADD R1 R2 R3
ADD R2 R0 R1
ADD R3 R0 R2

DEC R4
BRH zero .STOP
STR R3 M1
JMP .LOOP

.STOP HLT

/loads value
.LOAD LDI R2 1
LDI R4 4
RET