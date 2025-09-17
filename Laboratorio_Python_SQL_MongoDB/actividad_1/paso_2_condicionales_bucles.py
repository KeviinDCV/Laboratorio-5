# Paso 2: Condicionales y bucles

print("CONDICIONALES Y BUCLES")
print("=" * 30)

# 1. Condicionales básicos
print("\n1. PAR O IMPAR:")
try:
    numero = int(input("Ingresa un número: "))
    if numero % 2 == 0:
        print(f"{numero} es PAR")
    else:
        print(f"{numero} es IMPAR")
except:
    print("Número inválido")

# 2. Sistema de calificaciones
print("\n2. CALIFICACIONES:")
try:
    nota = float(input("Tu calificación (0-10): "))
    if nota >= 9:
        print("EXCELENTE")
    elif nota >= 7:
        print("BUENO")
    elif nota >= 5:
        print("APROBADO")
    else:
        print("REPROBADO")
except:
    print("Calificación inválida")

# 3. Bucle for - cuadrados
print("\n3. CUADRADOS (1-10):")
for i in range(1, 11):
    print(f"{i}² = {i**2}")

# 4. Bucle for con lista
print("\n4. LISTA DE ESTUDIANTES:")
estudiantes = ["Ana", "Carlos", "María", "Pedro"]
for i, nombre in enumerate(estudiantes, 1):
    print(f"{i}. {nombre}")

# 5. Bucle while - juego simple
print("\n5. JUEGO DE ADIVINANZA:")
numero_secreto = 7
intentos = 0
adivinado = False

while not adivinado and intentos < 3:
    try:
        intento = int(input(f"Intento {intentos + 1}: Adivina (1-10): "))
        intentos += 1
        
        if intento == numero_secreto:
            print(f"¡Correcto! Era {numero_secreto}")
            adivinado = True
        elif intento < numero_secreto:
            print("Muy bajo")
        else:
            print("Muy alto")
    except:
        print("Número inválido")

if not adivinado:
    print(f"Perdiste. Era {numero_secreto}")

# 6. Contador con while
print("\n6. CONTADOR:")
numeros = []
while True:
    entrada = input("Número (o 'fin'): ")
    if entrada.lower() == 'fin':
        break
    try:
        numeros.append(float(entrada))
    except:
        print("Número inválido")

if numeros:
    print(f"Ingresaste {len(numeros)} números")
    print(f"Suma: {sum(numeros)}")
    print(f"Promedio: {sum(numeros)/len(numeros):.2f}")

print("\nFin del ejercicio")
