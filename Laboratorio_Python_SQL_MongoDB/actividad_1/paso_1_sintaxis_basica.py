# Paso 1: Sintaxis básica de Python

print("=" * 50)
print("SINTAXIS BÁSICA DE PYTHON")
print("=" * 50)

# Mensajes básicos
print("\n1. MENSAJES:")
print("Hola mundo")
print("Mi primer programa Python")

# Variables
print("\n2. VARIABLES:")

# Números enteros
edad = 20
estudiantes = 25
año = 2024

print(f"Edad: {edad}")
print(f"Estudiantes: {estudiantes}")
print(f"Año: {año}")

# Números decimales
precio = 15.99
promedio = 8.5
temperatura = 23.7

print(f"Precio: {precio}")
print(f"Promedio: {promedio}")
print(f"Temperatura: {temperatura}°C")

# Texto
nombre = "Juan Pérez"
universidad = "Universidad Nacional"
materia = "Programación"

print(f"Nombre: {nombre}")
print(f"Universidad: {universidad}")
print(f"Materia: {materia}")

# Operaciones matemáticas
print("\n3. OPERACIONES:")

a = 15
b = 7

print(f"{a} + {b} = {a + b}")
print(f"{a} - {b} = {a - b}")
print(f"{a} * {b} = {a * b}")
print(f"{a} / {b} = {a / b}")
print(f"{a} ** 2 = {a ** 2}")

# Concatenación de texto
print("\n4. CONCATENACIÓN:")

nombre_completo = nombre + " García"
mensaje = "Hola " + nombre + ", bienvenido"
info = f"Estudiante {nombre} tiene {edad} años"

print(nombre_completo)
print(mensaje)
print(info)

# Entrada del usuario
print("\n5. INPUT:")

nombre_user = input("Tu nombre: ")
edad_user = input("Tu edad: ")

try:
    edad_num = int(edad_user)
    print(f"Hola {nombre_user}, tienes {edad_num} años")
except:
    print("Edad inválida")

# Ejercicio simple
print("\n6. EJERCICIO:")

try:
    base = float(input("Base del rectángulo: "))
    altura = float(input("Altura: "))
    area = base * altura
    print(f"Área: {area}")
except:
    print("Error en los números")

print("\nFin del ejercicio")
