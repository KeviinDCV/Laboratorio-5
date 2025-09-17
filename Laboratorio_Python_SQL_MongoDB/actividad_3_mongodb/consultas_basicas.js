// Consultas básicas MongoDB

use('laboratorio_estudiantes');

// 1. Consultar todos los documentos
print("1. Todos los estudiantes:");
db.Estudiantes.find().forEach(doc => {
    print(`${doc.nombre} (${doc.edad} años) - ${doc.ciudad}`);
});

// 2. Filtrar por ciudad
print("\n2. Estudiantes de Bogotá:");
db.Estudiantes.find({"ciudad": "Bogotá"}).forEach(doc => {
    print(`${doc.nombre} (${doc.edad} años)`);
});

print("\nEstudiantes de Medellín:");
db.Estudiantes.find({"ciudad": "Medellín"}).forEach(doc => {
    print(`${doc.nombre} (${doc.edad} años)`);
});

// 3. Estudiantes mayores de 20 años
print("\n3. Mayores de 20 años:");
db.Estudiantes.find({"edad": {$gt: 20}}).forEach(doc => {
    print(`${doc.nombre} (${doc.edad} años) - ${doc.ciudad}`);
});

// 4. Consultas combinadas
print("\n4. Bogotá y mayores de 20:");
db.Estudiantes.find({
    "ciudad": "Bogotá", 
    "edad": {$gt: 20}
}).forEach(doc => {
    print(`${doc.nombre} (${doc.edad} años)`);
});

// 5. Agregaciones
print("\n5. Estudiantes por ciudad:");
db.Estudiantes.aggregate([
    {$group: {_id: "$ciudad", cantidad: {$sum: 1}}},
    {$sort: {cantidad: -1}}
]).forEach(result => {
    print(`${result._id}: ${result.cantidad} estudiantes`);
});

// 6. Estadísticas
print("\n6. Estadísticas:");
let stats = db.Estudiantes.aggregate([
    {$group: {
        _id: null,
        total: {$sum: 1},
        edadMin: {$min: "$edad"},
        edadMax: {$max: "$edad"},
        edadPromedio: {$avg: "$edad"}
    }}
]).toArray()[0];

print(`Total: ${stats.total}`);
print(`Edad mínima: ${stats.edadMin}`);
print(`Edad máxima: ${stats.edadMax}`);
print(`Promedio: ${Math.round(stats.edadPromedio * 10) / 10}`);
