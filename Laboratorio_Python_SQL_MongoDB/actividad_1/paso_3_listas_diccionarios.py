# Paso 3: Listas y diccionarios

print("LISTAS Y DICCIONARIOS")
print("=" * 30)

# 1. Listas básicas
print("\n1. LISTA DE ESTUDIANTES:")
estudiantes = ["Ana García", "Carlos López", "María Rodríguez"]

for i, estudiante in enumerate(estudiantes, 1):
    print(f"{i}. {estudiante}")

# Agregar estudiantes
estudiantes.append("Pedro Martínez")
estudiantes.append("Laura Hernández")

print(f"\nTotal estudiantes: {len(estudiantes)}")

# 2. Operaciones con listas
print("\n2. CALIFICACIONES:")
calificaciones = [8.5, 9.2, 7.8, 6.5, 9.8]

print(f"Calificaciones: {calificaciones}")
print(f"Mayor: {max(calificaciones)}")
print(f"Menor: {min(calificaciones)}")
print(f"Promedio: {sum(calificaciones)/len(calificaciones):.2f}")

# 3. Diccionarios
print("\n3. INFORMACIÓN DE CONTACTO:")
contacto = {
    "nombre": "Ana García",
    "email": "ana@email.com",
    "telefono": "555-1234",
    "ciudad": "Bogotá"
}

print("Información:")
for clave, valor in contacto.items():
    print(f"{clave}: {valor}")

# Agregar información
contacto["edad"] = 22
contacto["carrera"] = "Ingeniería"

print(f"\nInformación actualizada:")
print(f"Nombre: {contacto['nombre']}")
print(f"Edad: {contacto['edad']}")
print(f"Carrera: {contacto['carrera']}")

# 4. Lista de diccionarios
print("\n4. BASE DE DATOS:")
base_datos = [
    {"id": 1, "nombre": "Ana García", "edad": 20, "ciudad": "Bogotá"},
    {"id": 2, "nombre": "Carlos López", "edad": 22, "ciudad": "Medellín"},
    {"id": 3, "nombre": "María Rodríguez", "edad": 19, "ciudad": "Cali"},
    {"id": 4, "nombre": "Pedro Martínez", "edad": 21, "ciudad": "Bogotá"}
]

print("Estudiantes:")
for estudiante in base_datos:
    print(f"{estudiante['id']}. {estudiante['nombre']} ({estudiante['edad']}) - {estudiante['ciudad']}")

# 5. Consultas en la base de datos
print("\n5. CONSULTAS:")

# Estudiantes de Bogotá
bogota = [e for e in base_datos if e['ciudad'] == 'Bogotá']
print(f"Estudiantes de Bogotá: {len(bogota)}")
for e in bogota:
    print(f"  - {e['nombre']}")

# Mayores de 20
mayores = [e for e in base_datos if e['edad'] > 20]
print(f"\nMayores de 20: {len(mayores)}")
for e in mayores:
    print(f"  - {e['nombre']} ({e['edad']})")

# 6. Función para agregar estudiante
def agregar_estudiante():
    print("\n6. AGREGAR ESTUDIANTE:")
    try:
        nombre = input("Nombre: ")
        edad = int(input("Edad: "))
        ciudad = input("Ciudad: ")
        
        nuevo_id = max([e['id'] for e in base_datos]) + 1
        nuevo = {
            "id": nuevo_id,
            "nombre": nombre,
            "edad": edad,
            "ciudad": ciudad
        }
        
        base_datos.append(nuevo)
        print(f"Estudiante {nombre} agregado con ID {nuevo_id}")
        
    except:
        print("Error en los datos")

# Ejecutar función
agregar_estudiante()

# Mostrar estadísticas finales
print(f"\nTotal final: {len(base_datos)} estudiantes")

print("\nFin del ejercicio")
