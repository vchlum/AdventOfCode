map = []
lines = []
with open("3.input", "r", encoding="utf-8") as file:
    lines = file.readlines()
for line in lines:
    map.append(list(line.strip()))

def check_square(i1, j1, i2, j2, size1, size2):
    if i1 + size1 >= len(map) or j1 - size2 < 0 or i2 + size1 >= len(map) or j2 - size2 < 0:
        return 0
    if map[i1 + size1][j1 - size2] == "#" and map[i2 + size1][j2 - size2] == "#":
        return 1
    return 0
    
num = 0
for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] == "#":
            for j2 in range(j + 1, len(map[i])):
                for i2 in range(i, len(map) - 1):
                    if map[i2][j2] == "#":
                        num += check_square(i, j, i2, j2, j2 - j, i2 - i)
print(num)