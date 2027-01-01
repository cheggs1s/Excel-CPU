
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

### Core Instructions

| Instruction | Opcode   | Description                               |
| ----------- | -------- | ----------------------------------------- |
| NOP         | `0000` | No operation. Also used to select RAM.    |
| ADD         | `0001` | Adds two registers.                       |
| SUB         | `0010` | Subtracts two registers.                  |
| LSH         | `0011` | Left-shifts a register.                   |
| RSH         | `0100` | Right-shifts a register.                  |
| LDI         | `0101` | Loads an immediate value into a register. |
| ADI         | `0110` | Adds an immediate value to a register.    |
| AND         | `0111` | Performs a bitwise AND.                   |
| XOR         | `1000` | Performs a bitwise XOR.                   |
| JMP         | `1001` | Performs an unconditional jump.           |
| BRH         | `1010` | Performs a conditional branch.            |
| CAL         | `1011` | Calls a subroutine.                       |
| RET         | `1100` | Returns from a subroutine.                |
| LOD         | `1101` | Loads data from memory.                   |
| STR         | `1110` | Stores data in memory.                    |
| HLT         | `1111` | Halts execution.                          |

### Additional Instructions

These instructions are supported by the assembler and reuse existing opcodes.

|     | FORMAT           | Description                                            |
| --- | ---------------- | ------------------------------------------------------ |
| INC | `INC R1`       | Increments a register by 1.                            |
| DEC | `DEC R2`       | Decrements a register by 1.                            |
| CMP | `CMP R1 R2 R3` | Compares two registers through subtraction. Sets flags |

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
