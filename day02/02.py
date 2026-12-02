with open('etiquetas.txt', 'r') as f:
    lines = f.readlines()

res = 0
target = 'noel'

for i in range(0, len(lines)):
    line = lines[i]
    n = len(line)
    j = 0
    c = 0
    
    while j < n and c < 4:
        if line[j] == target[c]:
            c += 1

        j += 1

    res += (i + 1) if c == 4 else 0

print(res)