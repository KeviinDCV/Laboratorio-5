// Insertar documentos MongoDB

use('laboratorio_estudiantes');

// Documentos básicos
db.Estudiantes.insertMany([
  {"nombre": "Juan", "edad": 20, "ciudad": "Bogotá"},
  {"nombre": "Ana", "edad": 22, "ciudad": "Medellín"},
  {"nombre": "Luis", "edad": 19, "ciudad": "Cali"}
]);

// Más estudiantes
db.Estudiantes.insertMany([
  {"nombre": "María López", "edad": 21, "ciudad": "Bogotá"},
  {"nombre": "Carlos Martínez", "edad": 23, "ciudad": "Medellín"},
  {"nombre": "Diana Torres", "edad": 20, "ciudad": "Cartagena"},
  {"nombre": "Roberto Silva", "edad": 18, "ciudad": "Bogotá"},
  {"nombre": "Laura Hernández", "edad": 24, "ciudad": "Cali"}
]);

print("Documentos insertados");
print("Total:", db.Estudiantes.countDocuments());
