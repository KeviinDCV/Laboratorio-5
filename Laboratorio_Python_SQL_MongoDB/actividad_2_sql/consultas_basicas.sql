-- Consultas básicas SQL

-- 1. Consultar todos los registros
SELECT * FROM Estudiantes;
SELECT * FROM Estudiantes ORDER BY nombre;
SELECT * FROM Estudiantes ORDER BY edad;

-- 2. Filtrar por ciudad
SELECT * FROM Estudiantes WHERE ciudad = 'Bogotá';
SELECT * FROM Estudiantes WHERE ciudad = 'Medellín';
SELECT * FROM Estudiantes WHERE ciudad = 'Cali';

-- 3. Estudiantes mayores de 20 años
SELECT * FROM Estudiantes WHERE edad > 20;
SELECT * FROM Estudiantes WHERE edad >= 20;

-- 4. Consultas combinadas
SELECT * FROM Estudiantes WHERE ciudad = 'Bogotá' AND edad > 20;
SELECT * FROM Estudiantes WHERE ciudad IN ('Bogotá', 'Medellín');
SELECT * FROM Estudiantes WHERE edad BETWEEN 19 AND 22;

-- 5. Funciones agregadas
SELECT COUNT(*) FROM Estudiantes;
SELECT AVG(edad) FROM Estudiantes;
SELECT MAX(edad), MIN(edad) FROM Estudiantes;

-- 6. Consultas agrupadas
SELECT ciudad, COUNT(*) FROM Estudiantes GROUP BY ciudad ORDER BY COUNT(*) DESC;
SELECT ciudad, AVG(edad) FROM Estudiantes GROUP BY ciudad;

-- 7. Patrones de texto
SELECT * FROM Estudiantes WHERE nombre LIKE 'A%';
SELECT * FROM Estudiantes WHERE nombre LIKE '%a';
SELECT * FROM Estudiantes WHERE ciudad LIKE '%á';
