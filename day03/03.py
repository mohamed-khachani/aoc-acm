with open('cinta.txt', 'r') as f:
    lines = f.read().splitlines()

torre = []
for line in lines:
    keys = line.split(' ')
    
    if keys[0] == 'APILAR':
        torre.append(int(keys[1]))
    elif keys[0] == 'RETIRAR':
        if len(torre) > 0:
            torre.pop()
    elif keys[0] == 'DUPLICAR':
        if len(torre) > 0:
            torre.append(torre[-1])
    elif keys[0] == 'INTERCAMBIAR':
        if len(torre) > 1:
            last, prev = torre.pop(), torre.pop()
            torre.append(last)
            torre.append(prev)

    elif keys[0] == 'FUNDIR':
        if len(torre) > 1:
            last, prev = torre.pop(), torre.pop()
            torre.append(last + prev)

    # print(line, torre)

res = 0
for i in range(0, len(torre)):
    res += (i + 1) * torre[i]
print(res)