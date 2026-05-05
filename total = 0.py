total = 0
suma = 0
mayor = -1
menor = 21

excelente = 0
bueno = 0
aprobado = 0
desaprobado = 0

while True:
    nota = float(input("Ingrese nota (-1 para salir): "))

    if nota == -1:
        break

    if nota < 0 or nota > 20:
        print("Nota inválida")
        continue

    total += 1
    suma += nota

    if nota > mayor:
        mayor = nota
    if nota < menor:
        menor = nota

    if nota >= 17:
        excelente += 1
    elif nota >= 14:
        bueno += 1
    elif nota >= 11:
        aprobado += 1
    else:
        desaprobado += 1

if total > 0:
    promedio = suma / total

    print("Total:", total)
    print("Promedio:", promedio)
    print("Mayor:", mayor)
    print("Menor:", menor)
    print("Excelente:", excelente)
    print("Bueno:", bueno)
    print("Aprobado:", aprobado)
    print("Desaprobado:", desaprobado)
else:
    print("No se ingresaron notas")