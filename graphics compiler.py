from PIL import Image

#open image to convert all non transparent pixels to assembly code
image = Image.open("discord.png").convert("RGBA")

pixels = []

for y in range(32):
    for x in range(64):

        r, g, b, a = image.getpixel((x, y))

        if a > 0:
            pixels.append((x, y))
            
#pixel can be set manually via "(x,y)" in pixels list. Example: pixels = [(0, 0), (1, 1), (2, 2)] will set pixel at (0,0), (1,1) and (2,2)
            
#address is the byte containing the pixel, mask is the bitmask for the specific pixel switched on the byte
def mem_address(x, y):
    return 8 * y + (x // 8) 


def mask(x):
    bit_position = 7 - (x % 8)
    return 1 << bit_position

def generate_pixel(x, y):
    address = mem_address(x, y)
    bitmask = mask(x)
    
    instructions = [
        f"LOD R1 M{address}",
        f"LDI R2 {bitmask}",

        "XOR R1 R2 R3",
        "AND R1 R2 R4",
        "XOR R3 R4 R5",

        f"STR R5 M{address}"
    ]

    return instructions

#Main
with open("program.asm", "w") as file:
    file.write("NOP DISPLAY\n")

    for x, y in pixels:
        file.write(f"/ Pixel ({x}, {y})\n")

        for instruction in generate_pixel(x, y):
            file.write(instruction + "\n")

        file.write("\n")

    file.write("HLT\n")
    print("program.asm generated")
        
