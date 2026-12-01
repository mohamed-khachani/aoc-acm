def es_bisiesto(anio):
    return anio % 4 == 0 and (anio % 100 != 0 or anio % 400 == 0)

with open("input.txt", "r") as f:
    datos = list(map(int, f.read().split()))

n = datos[0]

# n = int(input())

# for i in range(n):
for anio in datos[1:n + 1]:
    # anio = int(input())
    contador = 1

    while not es_bisiesto(anio + contador):
        contador += 1

    print(contador, end=", ")





# for anio in datos[1:n + 1]:
#     contador = 1

#     while not es_bisiesto(anio + contador):
#         contador += 1

#     print(contador, end=", ")