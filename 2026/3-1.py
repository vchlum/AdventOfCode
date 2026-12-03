map = []
lines = []
with open("3.input", "r", encoding="utf-8") as file:
    lines = file.readlines()
for line in lines:
    map.append(list(line.strip()))

def check_square(i, j, size):
    if i + size >= len(map) or j + size >= len(map[i]):
        return 0
    if map[i + size][j] == "#" and map[i + size][j + size] == "#":
        return 1
    return 0
    
num = 0
for i in range(len(map)):
    for j in range(len(map[i])):
        if map[i][j] == "#":
            for k in range(j + 1, len(map[i])):
                if map[i][k] == "#":
                    num += check_square(i, j, k - j)
print(num)