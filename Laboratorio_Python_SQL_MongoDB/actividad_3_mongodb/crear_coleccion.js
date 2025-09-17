// Crear colección MongoDB

use('laboratorio_estudiantes');

db.createCollection("Estudiantes");
print("Colección creada");

db.Estudiantes.createIndex({ "nombre": 1 });
db.Estudiantes.createIndex({ "ciudad": 1 });
print("Índices creados");

show collections;
