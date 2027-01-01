# EXCEL 16-BIT CPU

A 16-bit processor built from scratch in Microsoft Excel 2016 using spreadsheet formulas to simulate the behavior of a conventional CPU. The project includes a custom instruction set, a Python assembler, and a graphics compiler for rendering images.

## Project Structure

| File                     | Description                                                                                         |
| ------------------------ | --------------------------------------------------------------------------------------------------- |
| `CPU.xlsx`             | The main processor containing the CPU architecture.                                                 |
| `demo.asm`             | An assembly demonstration of the processor's instructions and functionality.                        |
| `fibbonaci.asm`        | An assembly implementation of the Fibonacci sequence.                                               |
| `program.asm`          | The actual program that will be assembled.                                                          |
| `graphics compiler.py` | Converts image data into pixel coordinates and generates assembly instructions for the framebuffer. |
| `discord.png`          | Example image used to test the graphics compiler and framebuffer.                                   |
| `README.md`            | Project documentation.                                                                              |

## Instruction Set

The processor uses a custom 16-bit instruction format consisting of a 4-bit opcode and a 12-bit operand field. For more information, check out sheet "ASM" in CPU.xlsx

## Instruction Set

| Instruction | Format           | Description                                                             |
| ----------- | ---------------- | ----------------------------------------------------------------------- |
| NOP         | `NOP`          | Performs no operation.                                                  |
| NOP         | `NOP MAIN`     | Selects Main RAM.                                                       |
| NOP         | `NOP DISPLAY`  | Selects Display RAM.                                                    |
| ADD         | `ADD R1 R2 R3` | Adds R1 and R2, storing the result in R3.                               |
| SUB         | `SUB R1 R2 R3` | Subtracts R2 from R1, storing the result in R3.                         |
| LSH         | `LSH R1`       | Shifts a register left by one bit.                                      |
| RSH         | `RSH R1`       | Shifts a register right by one bit.                                     |
| LDI         | `LDI R1 10`    | Loads an immediate value into a register.                               |
| ADI         | `ADI R1 10`    | Adds an immediate value to a register.                                  |
| AND         | `AND R1 R2 R3` | Performs a bitwise AND between two registers, storing the result in R3. |
| XOR         | `XOR R1 R2 R3` | Performs a bitwise XOR between two registers, storing the result in R3. |
| JMP         | `JMP 10`       | Unconditionally jumps to an instruction address.                        |
| BRH         | `BRH zero 10`  | Branches to an instruction address if the specified condition is met.   |
| CAL         | `CAL 10`       | Calls a subroutine at the specified instruction address.                |
| RET         | `RET`          | Returns from a subroutine.                                              |
| LOD         | `LOD R1 M1`    | Loads data from memory into a register.                                 |
| STR         | `STR R1 M1`    | Stores register data into memory.                                       |
| HLT         | `HLT`          | Halts program execution.                                                |
| INC         | `INC R1`       | Increments a register by 1.                                             |
| DEC         | `DEC R1`       | Decrements a register by 1.                                             |
| CMP         | `CMP R1 R2 R3` | Compares two registers through subtraction and sets the flags.          |

### Branch Conditions

The `BRH` instruction supports the following conditions:

| Condition | Format              |
| --------- | ------------------- |
| Zero      | `BRH zero 10`     |
| Not Zero  | `BRH notzero 10`  |
| Carry     | `BRH carry 10`    |
| Not Carry | `BRH notcarry 10` |

### Additional Notes

- `INC`, `DEC`, and `ADI` share the same opcode and are distinguished by their immediate values.
- `CMP` reuses the `SUB` opcode and stores the comparison result in R0, while updating the processor flags.
- Labels can be used in place of numeric instruction addresses for jumps, branches, and subroutine calls.

### Assembler Syntax

- **Labels:** Use `.LABEL` before an instruction to define a label. Labels can be referenced elsewhere in the program.
- **Comments:** Lines beginning with `/` are ignored.
- **RAM Selection:** `NOP MAIN` selects Main RAM, while `NOP DISPLAY` selects Display RAM.
- **Registers:** `R0` to `R15` represent processor registers. `R0`is a zero register.
- **Memory:** `M0` to `M255` represent memory addresses.
- **Branch Conditions:** `zero`, `notzero`, `carry`, and `notcarry` are supported.

## Graphics and Framebuffer

The project includes a graphics compiler that converts images into instructions the processor can execute.

1. Place a PNG image in the project folder and change the input filename in the graphics compiler.py.
2. Assemble the generated program.asm instructions with assembler.py.
3. Copy the content in assembled.xlsx into the "program" tab on CPU.xlsx
4. Run the program by setting reset (AD1) to 0 and repeatedly press F9 (or use the accompanied autohotkey)

The framebuffer has a resolution of **64 × 32 pixels**.

## Technologies

- Microsoft Excel 2016
- Python 3.14.6
- PIL (Pillow)
- OpenPyXL

### Installation

```bash
python -m pip install openpyxl pillow
```

## Acknowledgments and Inspiration

This project was made with help and inspiration from other creators.

- **[MatBatWings](https://youtube.com/playlist?list=PL5LiOvrbVo8nPTtdXAdSmDWzu85zzdgRT&si=2EW-VKYCFmOkxXpb):** For the tutorial I followed while developing this project.
- **[Inkbox](https://www.youtube.com/watch?v=5rg7xvTJ8SU&t=306s):** For the original Excel-based CPU project that inspired me to build my own.
- **[AstroSam](https://www.youtube.com/watch?v=Zt0JfmV7CyI):** For additional inquries.
