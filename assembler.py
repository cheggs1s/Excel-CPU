from openpyxl import Workbook

instructions = {
    "NOP": "0000",
    "ADD": "0001",
    "SUB":  "0010",
    "LSH":  "0011",
    "RSH": "0100",
    "LDI":  "0101",
    "ADI":   "0110",
    "JMP": "0111",
    "BRH": "1000",
    
    "INC": "0110",
    "DEC": "0110",
    "CMP": "0010",
    
    "HLT": "1111",
}

registers = {
    "R0":  "0000",
    "R1":  "0001",
    "R2":  "0010",
    "R3":  "0011",
    "R4":  "0100",
    "R5":  "0101",
    "R6":  "0110",
    "R7":  "0111",
    "R8":  "1000",
    "R9":  "1001",
    "R10": "1010",
    "R11": "1011",
    "R12": "1100",
    "R13": "1101",
    "R14": "1110",
    "R15": "1111"
}

flags = {
    "zero": "0001", #1
    "nozero": "0010", #2
    "carry": "0011", #3
    "nocarry": "0100", #4
}

def assemble(input):
    parts = input.split()
    while len(parts) < 4:
        parts.append("0")
    
    opcode = instructions[parts[0]]
    
    operand = ""
    
    if parts[0] == "ADD" or parts[0] == "SUB":
        D1 = registers[parts[1]]
        D2 = registers[parts[2]]
        result = registers[parts[3]]
        if parts[0] == "CMP":
            result = "0000"
        operand = D1+D2+result
    elif parts[0] == "JMP":
        value = format(int(parts[1]), "08b")
        operand = "0000" + value
    elif parts[0] == "BRH":
        cond = flags[parts[1]]
        value = format(int(parts[2]), "08b")
        operand = cond + value
    elif parts[0] == "NOP" or parts[0] == "HLT":
        operand = "000000000000"
    else: 
        reg = registers[parts[1]]
        if parts[0] == "INC":
            value == "00000001"
        elif parts[0] == "DEC":
            value == "11111111"
        elif parts[0] == "ADI":
            value = format(int(parts[2]), "08b")
        operand = reg+value
    return opcode + operand 

def assemble_file(filename):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "program"

    row = 1

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if not line:
                continue
            if line.startswith("/"):
                continue
            machine_code = assemble(line)
            for column, bit in enumerate(machine_code, start=1):
                sheet.cell(row=row, column=column).value = int(bit)
            row += 1

    workbook.save("assembled.xlsx")
    print("Assembly complete!")
    
assemble_file("program.asm")