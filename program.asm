/ Input coordinates
LDI R1 10
LDI R2 5

/ Draw pixel
CAL .SET_PIXEL
HLT

.SET_PIXEL ADD R1 R0 R6

/ X / 8
RSH R1
RSH R1
RSH R1

/ Y * 8
LSH R2
LSH R2
LSH R2

/ Address
ADD R1 R2 R3

/ X mod 8
LDI R4 7
AND R6 R4 R5

/ Bit position
LDI R4 7
SUB R4 R5 R7

/ Mask = 1 << 5
LDI R8 1
LSH R8
LSH R8
LSH R8
LSH R8
LSH R8

/ Read old byte
NOP DISPLAY
LOD R9 M41

/ Turn on pixel
XOR R9 R8 R10
AND R9 R8 R11
XOR R10 R11 R12

/ Write updated byte
STR R12 M41

RET