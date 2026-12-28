from openpyxl import Workbook

labels = {}
instruction = []
pc = 1

opcodes = {
    "NOP": "0000",
    "ADD": "0001",
    "SUB":  "0010",
    "LSH":  "0011",
    "RSH": "0100",
    "LDI":  "0101",
    "ADI":   "0110",
    "JMP": "0111",
    "BRH": "1000",
    "CAL": "1001",
    "RET": "1010",
    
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
    "notzero": "0010", #2
    "carry": "0011", #3
    "notcarry": "0100", #4
}

def assemble(input):
    global row
    parts = input.split()
    for label in labels:
        if label in parts:
            parts[parts.index(label)] = str(labels[label])
    
    opcode = opcodes[parts[0]]
    operand = ""
    
    if parts[0] == "ADD" or parts[0] == "SUB":
        D1 = registers[parts[1]]
        D2 = registers[parts[2]]
        result = registers[parts[3]]
        if parts[0] == "CMP":
            result = "0000"
        operand = D1+D2+result
    elif parts[0] == "JMP":
        value = bin(int(parts[1]))[2:].zfill(8)
        operand = "0000" + value
    elif parts[0] == "BRH":
        cond = flags[parts[1]]
        value = bin(int(parts[2]))[2:].zfill(8)
        operand = cond + value
    elif parts[0] == "CAL":
        value = bin(int(parts[1]))[2:].zfill(8)
        operand = "0000" + value
    elif parts[0] == "RET":
        operand = "000000000000"
    elif parts[0] == "NOP" or parts[0] == "HLT":
        operand = "000000000000"
    else: 
        reg = registers[parts[1]]
        if parts[0] == "RSH" or parts[0] == "LSH":
            value = "00000000"
        elif parts[0] == "LDI" or parts[0] == "ADI":
            value = bin(int(parts[2]))[2:].zfill(8)
        elif parts[0] == "INC":
            value = "00000001"
        elif parts[0] == "DEC":
            value = "11111111"
        operand = reg+value
    return opcode + operand 

def assemble_file(filename):
    workbook = Workbook()
    sheet = workbook.active
    sheet.title = "program"

    row = 1
    col = 1

    with open(filename, "r") as file:
        for line in file:
            global pc
            line = line.strip()
            if not line:
                continue
            if line.startswith("/"):
                continue
            if line.startswith("."):
                label = line.split(" ")[0].strip()
                labels[label] = pc
                line = line.replace(label, "").strip()
            pc += 1
            instruction.append(line)    
        for item in instruction:
            assembled_line = assemble(item)
            for i in assembled_line:
                sheet.cell(row=row, column=col, value=i)
                col += 1
            row += 1
            col = 1
    workbook.save("assembled.xlsx")
    print("Assembly complete!")
    
assemble_file("program.asm")